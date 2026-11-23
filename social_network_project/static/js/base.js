const quitBoxElement           = document.querySelector("#quitBox")
const quitBoxCoverElement      = document.querySelector("#quitBoxCover")
const overLayElement           = document.querySelector("#overlay")
const quitFormElement          = document.querySelector("#quitForm")
const cancelButtonElement      = document.querySelector("#cancelQuitButton")
const continueButtonElement    = document.querySelector("#continueQuitButton")
const exitButtonElement        = document.querySelector("#exitButton")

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