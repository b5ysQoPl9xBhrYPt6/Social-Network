const textareaElement = document.querySelector("#caption textarea")
const goToPostFormElement = document.querySelector("#goToPostForm")


// goToPostFormElement.addEventListener("click", () => {
    // ...
// })

textareaElement.addEventListener("input", () => {
    textareaElement.style.height = "auto"
    textareaElement.style.height = textareaElement.scrollHeight + "px"
})

