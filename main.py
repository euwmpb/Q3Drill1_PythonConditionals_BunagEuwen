from pyscript import document

def compute_average(event):
    
    n1 = document.getElementById("num1").value
    n2 = document.getElementById("num2").value
    out = document.getElementById("result")

    if n1 == "" or n2 == "":
        out.innerText = "Please input both numbers"
        return
#This condition checks if the inputs are blank, then it turns the result area and makes it out.innerText so
#its basically the same.

    n1 = float(n1)
    n2 = float(n2)
#This converts the strings into numbers so python can use it, python cant do math with strings.
    avg = (n1 + n2) / 2
    if avg >= 90:
        Status = "Excellent"
    elif avg >= 85:
        Status = "Very Good"
    elif avg >= 80: 
        Status = "Good"
    elif avg >= 75:
        Status = "Passed"
    else:
        Status = "Failed"
#these conditions check the average and send a message based on the average.
    out.innerText = f"Average: {avg}, Status: {Status}"


    