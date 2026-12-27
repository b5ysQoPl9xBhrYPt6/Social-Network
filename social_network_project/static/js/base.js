const quitBoxElement           = document.querySelector("#quitBox")
const quitBoxCoverElement      = document.querySelector("#quitBoxCover")
const quitFormElement          = document.querySelector("#quitForm")
const cancelButtonElement      = document.querySelector("#cancelQuitButton")
const continueButtonElement    = document.querySelector("#continueQuitButton")
const exitButtonElement        = document.querySelector("#exitButton")
const firstLoginForm           = document.querySelector("#customizeBox")
const firstLoginButton         = document.querySelector("#firstLoginContinue")
const cover                    = document.querySelector("#firstLoginBoxCover")

cancelButtonElement.addEventListener("click", () => {
    quitBoxCoverElement.setAttribute("style", "display: none;")
})

exitButtonElement.addEventListener("click", () => {
    quitBoxCoverElement.removeAttribute("style")
})

continueButtonElement.addEventListener("submit", async (event) => {
    event.preventDefault()

    quitBoxCoverElement.setAttribute("style", "display: none;")

    const response = await fetch("send_logout/", {
        method: "POST",
        headers: {
            "X-CSRFToken": form.querySelector("input[name='csrfmiddlewaretoken']").value
        }
    })
})

quitBoxCoverElement.setAttribute("style", "display: none;")

if (firstLoginButton) {
    firstLoginForm.addEventListener("submit", async (event) => {
        event.preventDefault()
    
        const response = await fetch(firstLoginForm.action, {
            method: "POST",
            headers: {
                "X-CSRFToken": firstLoginForm.querySelector("input[name='csrfmiddlewaretoken']").value
            },
            body: new FormData(firstLoginForm)
        })
        
        const data = await response.json()
        console.log(data)

        if (data.success) {
            window.location.reload()
        }
    })
}