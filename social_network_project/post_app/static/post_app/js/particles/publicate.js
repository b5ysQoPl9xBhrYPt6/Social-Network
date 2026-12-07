const textareaElement          = document.querySelector("#caption textarea")
const goToPostFormElement      = document.querySelector("#goToPostForm")
const postFormCoverElement     = document.querySelector("#postFormCover")
const createPostContentElement = document.querySelector("#createPostContent")


goToPostFormElement.addEventListener("click", () => {
    postFormCoverElement.classList.remove("hidden")

    createPostContentElement.value = textareaElement.value
    console.log("asdasd")
})

textareaElement.addEventListener("input", () => {
    textareaElement.style.height = "auto"
    textareaElement.style.height = textareaElement.scrollHeight + "px"
})

