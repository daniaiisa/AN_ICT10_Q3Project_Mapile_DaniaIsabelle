from pyscript import document

def intram(event=None):
    reg = document.getElementById("reg").value
    if reg == "yes":
        clear = document.getElementById("clear").value
        if clear == "yes1":
            grd = document.getElementById("grd").value
            if grd == "g7":
                sect = document.getElementById("sect").value
                if sect == "ruby":
                    document.getElementById("result").innerText = "Welcome to Yellow Tigers!"
                    document.getElementById("team").src = "yellowtiger.webp"
                elif sect == "emerald":
                    document.getElementById("result").innerText = "Welcome to Green Hornets!"
                    document.getElementById("team").src = "greenhornet.webp"
                else:
                    document.getElementById("result").innerText = "Please input a valid section."
            if grd == "g8":
                sect = document.getElementById("sect").value
                if sect == "ruby":
                    document.getElementById("result").innerText = "Welcome to Blue Bears!"
                    document.getElementById("team").src = "bluebear.webp"
                elif sect == "emerald":
                    document.getElementById("result").innerText = "Welcome to Red Bulldogs!"
                    document.getElementById("team").src = "redbulldog.webp"
                else:
                    document.getElementById("result").innerText = "Please input a valid section."
            if grd == "g9":
                sect = document.getElementById("sect").value
                if sect == "ruby":
                    document.getElementById("result").innerText = "Welcome to Blue Bears!"
                    document.getElementById("team").src = "bluebear.webp"
                elif sect == "emerald":
                    document.getElementById("result").innerText = "Welcome to Red Bulldogs!"
                    document.getElementById("team").src = "redbulldog.webp"
                else:
                    document.getElementById("result").innerText = "Please input a valid section."
            if grd == "g10":
                sect = document.getElementById("sect").value
                if sect == "ruby":
                    document.getElementById("result").innerText = "Welcome to Yellow Tigers!"
                    document.getElementById("team").src = "yellowtiger.webp"
                elif sect == "emerald":
                    document.getElementById("result").innerText = "Welcome to Green Hornets!"
                    document.getElementById("team").src = "greenhornet.webp"
                else:
                    document.getElementById("result").innerText = "Please input a valid section."
        else:
            document.getElementById("result").innerText = "Please secure a clinic clearance"
    else:
        document.getElementById("result").innerText = "Please register First"