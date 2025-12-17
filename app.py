from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

UNIT_OPTIONS = {
    "length": [
        "meter",
        "kilometer",
        "centimeter",
        "millimeter",
        "mile",
        "yard",
        "foot",
        "inch",
    ],
    "weight": ["kilogram", "gram", "milligram", "pound", "ounce"],
    "temperature": ["celsius", "fahrenheit", "kelvin"],
}


def calculate_conversion(value, unit_from, unit_to, category):
    try:
        val = float(value)
        ans = 0

        # FACTORS: Everything converts to a "Base Unit" first
        # Length base = meter, Weight base = kilogram
        length_factors = {
            "meter": 1,
            "kilometer": 1000,
            "centimeter": 0.01,
            "millimeter": 0.001,
            "mile": 1609.34,
            "yard": 0.9144,
            "foot": 0.3048,
            "inch": 0.0254,
        }

        weight_factors = {
            "kilogram": 1,
            "gram": 0.001,
            "milligram": 0.000001,
            "pound": 0.453592,
            "ounce": 0.0283495,
        }

        # --- LOGIC ---
        if category == "length":
            # 1. Convert FROM input TO meters
            val_in_meters = val * length_factors[unit_from]
            # 2. Convert FROM meters TO target
            ans = val_in_meters / length_factors[unit_to]

        elif category == "weight":
            # 1. Convert FROM input TO kilograms
            val_in_kg = val * weight_factors[unit_from]
            # 2. Convert FROM kilograms TO target
            ans = val_in_kg / weight_factors[unit_to]

        else:  # Temperature (uses formulas, not just factors)
            # Step 1: Convert everything to Celsius
            c_val = val
            if unit_from == "fahrenheit":
                c_val = (val - 32) * 5 / 9
            elif unit_from == "kelvin":
                c_val = val - 273.15

            # Step 2: Convert Celsius to target
            if unit_to == "celsius":
                ans = c_val
            elif unit_to == "fahrenheit":
                ans = (c_val * 9 / 5) + 32
            elif unit_to == "kelvin":
                ans = c_val + 273.15

        return round(ans, 4)  # Round result to 4 decimal places

    except ValueError:
        return "Invalid Input"
    except KeyError:
        return "Unit not found"


@app.route("/answer")
def unit_table_answer():
    return render_template("answer.html", **request.args)


@app.route("/", methods=["GET"])
def home():
    return redirect(url_for("unit_table_form_length"))


@app.route("/length", methods=["GET", "POST"])
def unit_table_form_length():
    options = UNIT_OPTIONS["length"]

    if request.method == "POST":
        value = request.form.get("value")
        unit_from = request.form.get("unit_from")
        unit_to = request.form.get("unit_to")

        # FIX: Add "length" as the 4th argument
        ans = calculate_conversion(value, unit_from, unit_to, "length")

        return redirect(
            url_for(
                "unit_table_answer",
                result=ans,
                value=value,
                unit_from=unit_from,
                unit_to=unit_to,
            )
        )

    return render_template("form.html", mode="length", unit_list=options)


@app.route("/weight", methods=["GET", "POST"])
def unit_table_form_weight():
    options = UNIT_OPTIONS["weight"]

    if request.method == "POST":
        value = request.form.get("value")
        unit_from = request.form.get("unit_from")
        unit_to = request.form.get("unit_to")

        # FIX: Add "weight" as the 4th argument
        ans = calculate_conversion(value, unit_from, unit_to, "weight")

        return redirect(
            url_for(
                "unit_table_answer",
                result=ans,
                value=value,
                unit_from=unit_from,
                unit_to=unit_to,
            )
        )

    return render_template("form.html", mode="weight", unit_list=options)


@app.route("/temperature", methods=["GET", "POST"])
def unit_table_form_temperature():
    options = UNIT_OPTIONS["temperature"]

    if request.method == "POST":
        value = request.form.get("value")
        unit_from = request.form.get("unit_from")
        unit_to = request.form.get("unit_to")

        # FIX: Add "temperature" as the 4th argument
        ans = calculate_conversion(value, unit_from, unit_to, "temperature")

        return redirect(
            url_for(
                "unit_table_answer",
                result=ans,
                value=value,
                unit_from=unit_from,
                unit_to=unit_to,
            )
        )

    return render_template("form.html", mode="temperature", unit_list=options)


if __name__ == "__main__":
    app.run(debug=True)
