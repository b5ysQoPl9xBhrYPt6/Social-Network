const mainPageNav = document.querySelector("#mainPageNav")
const albomsPageNav = document.querySelector("#albomsPageNav")

const personalInfoPage = document.querySelector("#personalInfoPage")
const albomsPage = document.querySelector("#albomsPage")

mainPageNav.addEventListener("click", () => {
    personalInfoPage.removeAttribute("style")
    albomsPage.setAttribute("style", "display: none;")
})

albomsPageNav.addEventListener("click", () => {
    personalInfoPage.setAttribute("style", "display: none;")
    albomsPage.removeAttribute("style")
})
