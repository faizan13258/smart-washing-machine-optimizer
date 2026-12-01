
"""Mamdani Fuzzy Logic Controller for washing-machine recommendations.

Educational prototype using simulated design assumptions.
Outputs are not measurements from a real washing machine.
"""

import math

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl


INPUT_FEATURES = [
    "dirt_level",
    "load_kg",
    "fabric_type",
    "water_availability",
]

OUTPUT_TARGETS = [
    "wash_time_min",
    "water_consumption_l",
    "detergent_ml",
    "spin_speed_rpm",
]

ALLOWED_FABRICS = ["Cotton", "Synthetic", "Delicate", "Wool"]
ALLOWED_WATER = ["Low", "Medium", "High"]

# Representative values for categorical water availability.
WATER_MAPPING = {
    "Low": 20,
    "Medium": 60,
    "High": 100,
}

# Design limits for fabric-specific spin speed.
FABRIC_SPIN_LIMITS = {
    "Cotton": 1200,
    "Synthetic": 900,
    "Delicate": 700,
    "Wool": 600,
}


def validate_input(inputs):
    """Validate and normalize washing-machine inputs."""

    if not isinstance(inputs, dict):
        raise ValueError("Input must be provided as a dictionary.")

    missing = [
        key for key in INPUT_FEATURES if key not in inputs
    ]

    if missing:
        raise ValueError(
            f"Missing required inputs: {', '.join(missing)}"
        )

    try:
        dirt = float(inputs["dirt_level"])
        load = float(inputs["load_kg"])
    except (TypeError, ValueError):
        raise ValueError(
            "Dirt level and load must be numeric values."
        )

    if not math.isfinite(dirt) or not 0 <= dirt <= 100:
        raise ValueError(
            "Dirt level must be between 0 and 100."
        )

    if not math.isfinite(load) or not 0.1 <= load <= 10:
        raise ValueError(
            "Load must be between 0.1 and 10 kg."
        )

    if inputs["fabric_type"] not in ALLOWED_FABRICS:
        raise ValueError(
            f"Fabric type must be one of: {ALLOWED_FABRICS}"
        )

    if inputs["water_availability"] not in ALLOWED_WATER:
        raise ValueError(
            f"Water availability must be one of: {ALLOWED_WATER}"
        )

    return {
        "dirt_level": dirt,
        "load_kg": load,
        "fabric_type": inputs["fabric_type"],
        "water_availability": inputs["water_availability"],
    }


def build_fuzzy_system():
    """Create a Mamdani fuzzy inference system."""

    # Input variables.
    dirt = ctrl.Antecedent(
        np.arange(0, 101, 1), "dirt"
    )

    load = ctrl.Antecedent(
        np.arange(0.1, 10.01, 0.1), "load"
    )

    water = ctrl.Antecedent(
        np.arange(0, 101, 1), "water"
    )

    # Output variables.
    wash_time = ctrl.Consequent(
        np.arange(20, 121, 1), "wash_time"
    )

    water_usage = ctrl.Consequent(
        np.arange(15, 111, 1), "water_usage"
    )

    detergent = ctrl.Consequent(
        np.arange(5, 81, 1), "detergent"
    )

    spin = ctrl.Consequent(
        np.arange(400, 1201, 10), "spin"
    )

    # Input membership functions.
    dirt["low"] = fuzz.trimf(
        dirt.universe, [0, 0, 40]
    )
    dirt["medium"] = fuzz.trimf(
        dirt.universe, [20, 50, 80]
    )
    dirt["high"] = fuzz.trimf(
        dirt.universe, [60, 100, 100]
    )

    load["small"] = fuzz.trimf(
        load.universe, [0.1, 0.1, 4]
    )
    load["medium"] = fuzz.trimf(
        load.universe, [2, 5.5, 8]
    )
    load["large"] = fuzz.trimf(
        load.universe, [6, 10, 10]
    )

    water["low"] = fuzz.trimf(
        water.universe, [0, 0, 40]
    )
    water["medium"] = fuzz.trimf(
        water.universe, [20, 60, 90]
    )
    water["high"] = fuzz.trimf(
        water.universe, [70, 100, 100]
    )

    # Output membership functions.
    wash_time["short"] = fuzz.trimf(
        wash_time.universe, [20, 20, 60]
    )
    wash_time["medium"] = fuzz.trimf(
        wash_time.universe, [40, 70, 100]
    )
    wash_time["long"] = fuzz.trimf(
        wash_time.universe, [80, 120, 120]
    )

    water_usage["low"] = fuzz.trimf(
        water_usage.universe, [15, 15, 55]
    )
    water_usage["medium"] = fuzz.trimf(
        water_usage.universe, [35, 65, 90]
    )
    water_usage["high"] = fuzz.trimf(
        water_usage.universe, [70, 110, 110]
    )

    detergent["low"] = fuzz.trimf(
        detergent.universe, [5, 5, 35]
    )
    detergent["medium"] = fuzz.trimf(
        detergent.universe, [20, 42, 62]
    )
    detergent["high"] = fuzz.trimf(
        detergent.universe, [50, 80, 80]
    )

    spin["low"] = fuzz.trimf(
        spin.universe, [400, 400, 700]
    )
    spin["medium"] = fuzz.trimf(
        spin.universe, [550, 800, 1050]
    )
    spin["high"] = fuzz.trimf(
        spin.universe, [900, 1200, 1200]
    )

    dirt_levels = ["low", "medium", "high"]
    load_levels = ["small", "medium", "large"]
    water_levels = ["low", "medium", "high"]

    rules = []

    # Generate 27 IF-THEN rules.
    for dirt_index, dirt_level in enumerate(dirt_levels):

        for load_index, load_level in enumerate(load_levels):

            for water_level in water_levels:

                # Washing time depends on dirt and load.
                time_index = min(
                    2,
                    dirt_index + (1 if load_index == 2 else 0)
                )

                # Low water availability increases wash time.
                if water_level == "low":
                    time_index = min(2, time_index + 1)

                time_label = [
                    "short", "medium", "long"
                ][time_index]

                # Water usage depends on availability and load.
                if water_level == "low":
                    water_label = "low"

                elif water_level == "medium":
                    water_label = (
                        "high" if load_index == 2 else "medium"
                    )

                else:
                    water_label = [
                        "low", "medium", "high"
                    ][load_index]

                # Detergent depends on dirt and load.
                detergent_index = min(
                    2,
                    max(dirt_index, load_index - 1)
                )

                detergent_label = [
                    "low", "medium", "high"
                ][detergent_index]

                # Larger loads receive a lower spin category.
                spin_label = {
                    "small": "high",
                    "medium": "medium",
                    "large": "low",
                }[load_level]

                # IMPORTANT:
                # Multiple output terms must be passed as a list.
                rule = ctrl.Rule(
                    dirt[dirt_level]
                    & load[load_level]
                    & water[water_level],
                    [
                        wash_time[time_label],
                        water_usage[water_label],
                        detergent[detergent_label],
                        spin[spin_label],
                    ],
                )

                rules.append(rule)

    # Build the complete control system.
    fuzzy_system = ctrl.ControlSystem(rules)

    return fuzzy_system


def predict_fuzzy(inputs):
    """Generate washing recommendations using fuzzy inference."""

    clean_inputs = validate_input(inputs)

    simulation = ctrl.ControlSystemSimulation(
        build_fuzzy_system()
    )

    simulation.input["dirt"] = clean_inputs["dirt_level"]
    simulation.input["load"] = clean_inputs["load_kg"]

    simulation.input["water"] = WATER_MAPPING[
        clean_inputs["water_availability"]
    ]

    # Perform fuzzy inference.
    simulation.compute()

    # Read all four output values.
    predictions = {
        "wash_time_min": float(
            simulation.output["wash_time"]
        ),
        "water_consumption_l": float(
            simulation.output["water_usage"]
        ),
        "detergent_ml": float(
            simulation.output["detergent"]
        ),
        "spin_speed_rpm": float(
            simulation.output["spin"]
        ),
    }

    # Apply the fabric-specific spin-speed limit.
    fabric_limit = FABRIC_SPIN_LIMITS[
        clean_inputs["fabric_type"]
    ]

    predictions["spin_speed_rpm"] = min(
        predictions["spin_speed_rpm"],
        fabric_limit,
    )

    # Check that all predictions are valid numbers.
    if not all(
        math.isfinite(value)
        for value in predictions.values()
    ):
        raise ValueError(
            "Fuzzy controller generated an invalid output."
        )

    predictions = {
        key: round(value, 2)
        for key, value in predictions.items()
    }

    return {
        "inputs": clean_inputs,
        "predictions": predictions,
    }
