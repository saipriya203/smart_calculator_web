from flask import Flask, render_template, request

# Creating Flask App with default folders
app = Flask(__name__)


# Home Route
@app.route('/', methods=['GET', 'POST'])
def calculator():

    result = ""

    # When user clicks Calculate button
    if request.method == 'POST':

        try:
            # Getting input values
            num1 = float(request.form['num1'])
            num2 = float(request.form['num2'])

            # Getting selected operation
            operation = request.form['operation']

            # Addition
            if operation == 'add':
                result = num1 + num2

            # Subtraction
            elif operation == 'subtract':
                result = num1 - num2

            # Multiplication
            elif operation == 'multiply':
                result = num1 * num2

            # Division
            elif operation == 'divide':

                # Division by zero handling
                if num2 == 0:
                    result = "Cannot divide by zero"

                else:
                    result = num1 / num2

        except:
            result = "Invalid Input"

    # Sending result to frontend
    return render_template('index.html', result=result)


# Run Flask Application
if __name__ == '__main__':
    app.run(debug=True)