const code1 = document.querySelector("#code_1")
const code2 = document.querySelector("#code_2")
const code3 = document.querySelector("#code_3")
const code4 = document.querySelector("#code_4")
const code5 = document.querySelector("#code_5")
const code6 = document.querySelector("#code_6")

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