from pyscript import document

def passwrdcheck(event=None):
    password = document.getElementById("password").value

    has_letter = False
    has_number = False

    for char in password:
        if char.isalpha():
            has_letter = True
        if char.isdigit():
            has_number = True

    if len(password) < 10:
        document.getElementById("result").innerText = "Password must be at least 10 characters long."

    elif not has_letter:
        document.getElementById("result").innerText = "Password must contain at least one letter."

    elif not has_number:
        document.getElementById("result").innerText = "Password must contain at least one number."

    else:
        document.getElementById("result").innerText = "Account created successfully!"