from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_bmi(weight, height):
    """Calculates BMI from weight (kg) and height (cm)."""
    if height == 0:
        return None
    # Convert height from cm to meters before calculation
    height_m = height / 100
    return weight / (height_m ** 2)

def interpret_bmi(bmi):
    """Interprets the BMI value into a category."""
    if bmi is None:
        return "Invalid Input"
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obesity"

@app.route('/', methods=['GET', 'POST'])
def bmi_calculator():
    bmi_result = None
    bmi_category = None
    error = None

    if request.method == 'POST':
        try:
            # Get form data and convert to float
            weight_kg = float(request.form['weight'])
            height_cm = float(request.form['height'])

            if weight_kg <= 0 or height_cm <= 0:
                error = "Weight and height must be positive numbers."
            else:
                # If input is valid, calculate and interpret BMI
                bmi_value = calculate_bmi(weight_kg, height_cm)
                if bmi_value:
                    bmi_result = f"{bmi_value:.2f}"
                    bmi_category = interpret_bmi(bmi_value)
                else:
                    error = "Height cannot be zero."

        except ValueError:
            error = "Invalid input. Please enter valid numbers for weight and height."
        except Exception as e:
            error = f"An unexpected error occurred: {e}"

        # Render the result template with the calculated data or an error
        return render_template('result.html', bmi=bmi_result, category=bmi_category, error=error)

    # For a GET request, just show the main page
    return render_template('index.html')

if __name__ == '__main__':
    # Setting debug=True is useful for development
    app.run(debug=True)
