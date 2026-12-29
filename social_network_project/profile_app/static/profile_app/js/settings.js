const editButtons = document.querySelectorAll('.edit-btn')
const cancelButtons = document.querySelectorAll('.cancel-btn')

const addAvatarButton = document.querySelector('#addAvatarButton')
const addAvatarInput = document.querySelector('#addAvatarInput')
const cancelImageButton = document.querySelector('#cancelImageButton')
const avatarImg = document.querySelector('#avatarImg')
const usernameInput = document.querySelector('#usernameInput')

editButtons.forEach(button => {
    button.addEventListener("click", function() {
        button.closest(".container-form").classList.add("edit")
        button.closest(".container-form").querySelectorAll(".dissabled-input").forEach(input=>{
            input.disabled = false
        })
    })
})

cancelButtons.forEach(button => {
    button.addEventListener("click", function() {
        button.closest(".container-form").classList.remove("edit")
        button.closest(".container-form").querySelectorAll(".dissabled-input").forEach(input=>{
            input.disabled = true
        })
    })
})


addAvatarButton.addEventListener("click", () => {
    addAvatarInput.click()
})

addAvatarInput.addEventListener("change", ()=>{
    const file = addAvatarInput.files[0]
    if (file){
        avatarImg.src = URL.createObjectURL(file)
    };
})

cancelImageButton.addEventListener('click' , ()=>{
    avatarImg.src = avatarImg.dataset.originalSrc
    usernameInput.value = usernameInput.dataset.originalValue
})

const imageForm = document.querySelector('#imageForm')
const username = document.querySelector("#username")

function sendingForm(form, execute) {
    form.addEventListener('submit', async (event) => {
        event.preventDefault()
        const response = await fetch(form.action, {
            method: "POST",
            headers: {
                "X-CSRFToken": form.querySelector("input[name='csrfmiddlewaretoken']").value
            },
            body: new FormData(form)
        })
        const data = await response.json()
        execute(data)
    })
}

sendingForm(imageForm , (data)=>{
    console.log(data);
    
    imageForm.classList.remove('edit')
    username.textContent = "@" + usernameInput.value
    avatarImg.dataset.originalSrc = avatarImg.src
    usernameInput.dataset.originalValue = usernameInput.value
})


const passwordForm = document.querySelector('#passwordForm')
const oldPassword = document.querySelector("#oldPassword")
const newPassword1 = document.querySelector("#newPassword1")
const newPassword2 = document.querySelector("#newPassword2")
const cancelPasswordButton = document.querySelector("#cancelPasswordButton")

cancelPasswordButton.addEventListener('click' , ()=>{
    oldPassword.value = ""
    newPassword1.value = ""
    newPassword2.value = ""
})

sendingForm(passwordForm , (data)=>{
    console.log(data);
    
    passwordForm.classList.remove('edit')
    oldPassword.value = ""
    newPassword1.value = ""
    newPassword2.value = ""
})

const confirmEmailModal = document.querySelector('#confirmEmailModal')

const mainInfoForm = document.querySelector('#mainInfoForm')
const nameInput = document.querySelector("#nameInput")
const emailInput = document.querySelector("#emailInput")
const lastNameInput = document.querySelector("#lastNameInput")
const birthDateInput = document.querySelector("#birthDateInput")
const cancelMainInfoButton = document.querySelector("#cancelMainInfoButton")
const verifyformOverlay = document.querySelector("#verifyformOverlay")

cancelMainInfoButton.addEventListener('click' , ()=>{
    nameInput.value = nameInput.dataset.valueOriginal
    emailInput.value = emailInput.dataset.valueOriginal
    lastNameInput.value = lastNameInput.dataset.valueOriginal
    birthDateInput.value = birthDateInput.dataset.valueOriginal
})

sendingForm(mainInfoForm , (data)=>{
    mainInfoForm.classList.remove('edit')
    nameInput.dataset.valueOriginal = nameInput.value
    lastNameInput.dataset.valueOriginal = lastNameInput.value
    birthDateInput.dataset.valueOriginal = birthDateInput.value
    mainInfoForm.querySelectorAll(".dissabled-input").forEach(input=>{
        input.disabled = true
    })

    if (data.change_email){
        verifyformOverlay.removeAttribute("style")
    };
})

sendingForm(confirmEmailModal.querySelector('form'), (data)=>{
    if (data.success){
        emailInput.value = data.email
        emailInput.dataset.valueOriginal = data.email
        verifyformOverlay.setAttribute("style", "display: none;")
    }else{
        console.log(data.errors)
    }
})

confirmEmailModal.querySelector("button[type='reset']").addEventListener("click", ()=>{
    emailInput.value = emailInput.dataset.valueOriginal
    verifyformOverlay.setAttribute("style", "display: none;")
})


const signatureForm = document.querySelector('#signatureForm')
const cancelSignatureButton = document.querySelector('#cancelSignatureButton')

sendingForm(signatureForm, (data)=>{
    
})