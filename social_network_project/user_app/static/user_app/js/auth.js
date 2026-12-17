const STYLE_NO_DISPLAY = "display: none;"


const authDivElement                      = document.querySelector("#regLogDiv")

const regElement                          = document.querySelector("#regTitle")
const logElement                          = document.querySelector("#logTitle")

const mailInputElement                    = document.querySelector("#mailInput")
const passwordElement                     = document.querySelector("#passwordInputText")
const confirmPasswordElement              = document.querySelector("#confirmPasswordInputText")
const authPasswordElement                 = document.querySelector("#authPasswordInputText")

const regFormElement                      = document.querySelector("#regForm")
const logFormElement                      = document.querySelector("#logForm")
const verifyFormElement                   = document.querySelector("#confirmForm")

const verifyFormBlockElement              = document.querySelector("#verifyCodeBlock")
const regLogFormBlockElement              = document.querySelector("#authBox")

const welcomeTextElement                  = document.querySelector("#welcomeText")

const showPasswordTextElement             = document.querySelector("#showPasswordText")
const showConfirmPasswordTextElement      = document.querySelector("#showConfirmPasswordText")
const showAuthPasswordTextElement         = document.querySelector("#showAuthPasswordText")

const hidePasswordTextElement             = document.querySelector("#hidePasswordText")
const hideConfirmPasswordTextElement      = document.querySelector("#hideConfirmPasswordText")
const hideAuthPasswordTextElement         = document.querySelector("#hideAuthPasswordText")

const code1 = document.querySelector("#code_1")
const code2 = document.querySelector("#code_2")
const code3 = document.querySelector("#code_3")
const code4 = document.querySelector("#code_4")
const code5 = document.querySelector("#code_5")
const code6 = document.querySelector("#code_6")

const regErrorMessagesElement             = document.querySelector("#regErrorMessages")
const logErrorMessagesElement             = document.querySelector("#logErrorMessages")
const verifyErrorMessagesElement          = document.querySelector("#verifyErrorMessages")


// ============= FORMS FETCH REQUESTS =============

let isSending = false
function sendFormAction(form, execute) {
    form.addEventListener('submit', async (event) => {
        event.preventDefault()
        if (isSending == false) {
            isSending = true
            const response = await fetch(form.action, {
                method: "POST",
                headers: {
                    "X-CSRFToken": form.querySelector("input[name='csrfmiddlewaretoken']").value
                },
                body: new FormData(form)
            })
            const data = await response.json()
            execute(data)
            isSending = false
        }
    })
}

sendFormAction(regFormElement, (data) => {
    if (data.success) {
        console.log(data)
        verifyFormBlockElement.removeAttribute("style")
        regLogFormBlockElement.setAttribute("style", STYLE_NO_DISPLAY)
    } else {
        console.log(data.errors)

        regErrorMessagesElement.replaceChildren()
        
        for (const keyName in data.errors) {
            for (const error of data.errors[keyName]) {
                const listElement = document.createElement("li")
                listElement.textContent = error
                regErrorMessagesElement.appendChild(listElement)
            }
        }
        regErrorMessagesElement.removeAttribute("style")
    }
})

sendFormAction(verifyFormElement, (data) => {
    if (data.success) {
        verifyFormBlockElement.setAttribute("style", STYLE_NO_DISPLAY)
        regLogFormBlockElement.removeAttribute("style")
        goto("log")
    } else {
        console.log(data.errors)
        
        verifyErrorMessagesElement.replaceChildren()

        let previousError = ""
        for (const keyName in data.errors) {
            for (const error of data.errors[keyName]) {
                if (error != previousError) {
                    const listElement = document.createElement("li")
                    listElement.textContent = error
                    verifyErrorMessagesElement.appendChild(listElement)

                    previousError = error
                }
            }
        }

        verifyErrorMessagesElement.removeAttribute("style")
    }
})

sendFormAction(logFormElement, (data) => {
    if (data.success) {
        // console.log(data)
        window.location.href = '/';
    } else {
        console.log(data.errors)
        
        logErrorMessagesElement.replaceChildren()

        for (const keyName in data.errors) {
            for (const error of data.errors[keyName]) {
                const listElement = document.createElement("li")
                listElement.textContent = error
                logErrorMessagesElement.appendChild(listElement)
            }
        }
        logErrorMessagesElement.removeAttribute("style")
    }
})


// ============= REG / LOG NAVIGATION =============

function goto(page) {
    if (page == "reg") {
        regElement.style.color = "#070A1C"
        regElement.style.textDecoration = "underline"
        logElement.style.color = "#81818D"
        logElement.style.textDecoration = "none"

        welcomeTextElement.textContent = "Приєднуйся до World IT"
        
        regFormElement.removeAttribute("style")
        logFormElement.setAttribute("style", STYLE_NO_DISPLAY)
    } else {
        regElement.style.color = "#81818D"
        regElement.style.textDecoration = "none"
        logElement.style.color = "#070A1C"
        logElement.style.textDecoration = "underline"

        welcomeTextElement.textContent = "Раді тебе знову бачити!"

        regFormElement.setAttribute("style", STYLE_NO_DISPLAY)
        logFormElement.removeAttribute("style")
    }
}

regElement.addEventListener("click", () => {
    goto("reg")
})

logElement.addEventListener("click", () => {
    goto("log")
})

goto("reg")


// ========== PASSWORD FIELDS VISIBILITY ==========

/**
 * @param {Element} inputElement
 * @param {Element} showIcon
 * @param {Element} hideIcon
 */
function changeVisibility(inputElement, showIcon, hideIcon) {
    inputElement.toggleAttribute("value")
    if (inputElement.hasAttribute("value")) {
        inputElement.setAttribute("type", "text")
        
        showIcon.setAttribute("style", STYLE_NO_DISPLAY)
        hideIcon.removeAttribute("style")
    } else {
        inputElement.setAttribute("type", "password")
        
        showIcon.removeAttribute("style")
        hideIcon.setAttribute("style", STYLE_NO_DISPLAY)
    }
}


showPasswordTextElement.addEventListener("click", () => {
    changeVisibility(passwordElement, showPasswordTextElement, hidePasswordTextElement)
})

showAuthPasswordTextElement.addEventListener("click", () => {
    changeVisibility(authPasswordElement, showAuthPasswordTextElement, hideAuthPasswordTextElement)
})

showConfirmPasswordTextElement.addEventListener("click", () => {
    changeVisibility(confirmPasswordElement, showConfirmPasswordTextElement, hideConfirmPasswordTextElement)
})

hidePasswordTextElement.addEventListener("click", () => {
    changeVisibility(passwordElement, showPasswordTextElement, hidePasswordTextElement)
})

hideAuthPasswordTextElement.addEventListener("click", () => {
    changeVisibility(authPasswordElement, showAuthPasswordTextElement, hideAuthPasswordTextElement)
})

hideConfirmPasswordTextElement.addEventListener("click", () => {
    changeVisibility(confirmPasswordElement, showConfirmPasswordTextElement, hideConfirmPasswordTextElement)
})

hidePasswordTextElement.setAttribute("style", STYLE_NO_DISPLAY)
hideConfirmPasswordTextElement.setAttribute("style", STYLE_NO_DISPLAY)
hideAuthPasswordTextElement.setAttribute("style", STYLE_NO_DISPLAY)

// ========= VERIFY FORM AUTO FIELD SELECT =========

code1.addEventListener("input", (event) => {
    if (event.data) {
        code2.focus()
    }
})

code2.addEventListener("input", (event) => {
    if (event.data) {
        code3.focus()
    }
})

code3.addEventListener("input", (event) => {
    if (event.data) {
        code4.focus()
    }
})

code4.addEventListener("input", (event) => {
    if (event.data) {
        code5.focus()
    }
})

code5.addEventListener("input", (event) => {
    if (event.data) {
        code6.focus()
    }
})

