// let isSending = false
function sendingForm(form, execute) {
    form.addEventListener('submit', async (event) => {
        event.preventDefault()
        // if (isSending == false) {
        //     isSending = true
            const response = await fetch(form.action, {
                method: "POST",
                headers: {
                    "X-CSRFToken": form.querySelector("input[name='csrfmiddlewaretoken']").value
                },
                body: new FormData(form)
            })
            const data = await response.json()
            execute(data)
        //     isSending = false
        // }
    })
}

//                      Open/Close form

const postForm = document.querySelector('#postFormCover');
const createPostButton = document.querySelector('#createPostButton');
const closePostButton = document.querySelector('#closeCreatePostForm');

createPostButton.addEventListener('click', ()=>{
    postForm.classList.remove('hidden');
})

closePostButton.addEventListener('click',()=>{
    postForm.classList.add('hidden');
})

closePostButton.addEventListener('click', (event) =>{
    if (event.target == postForm){
        postForm.classList.add('hidden');
    }
})

//                      Create/Turn on tags

const tagAddButton = document.getElementById("addTag")
const newTagContainer = document.getElementById("newTagContainer")
const tags = document.querySelectorAll(".tag-element")
const acceptTag = document.getElementById("acceptTag")
const newTagInput = document.querySelector("#newTagInput")

newTagContainer.style.display = 'none'

tags.forEach((tag)=> {
    tag.addEventListener("click", ()=>{
        tag.classList.toggle("active-tag")
        tag.querySelector("input").checked = ! tag.querySelector("input").checked
    })
})

tagAddButton.addEventListener("click", ()=>{
    tagAddButton.classList.add("hidden")
    newTagContainer.style.display = 'flex'
})

acceptTag.addEventListener("click", ()=>{
    if (newTagInput.value.trim() != "") {
        const newTag = document.createElement("div")
        newTag.classList.add("tag-element")
        newTag.classList.add("active-tag")
        newTag.innerHTML = `
            <input type="checkbox" class="hidden" value = "${newTagInput.value.trim()}"  name="new_tags" checked>
            <span class="font-regular">#${newTagInput.value.trim()}</span>
        `
        newTag.addEventListener('click', ( ) =>{
            newTag.classList.toggle("active-tag")
            newTag.querySelector("input").checked = ! newTag.querySelector("input").checked
        })
        document.querySelector(".tags-container").insertBefore(newTag, newTagContainer)
        newTagInput.value = ''
    }
    newTagContainer.style.display = 'none'
    tagAddButton.classList.remove("hidden")
})

//                      URLS

const urlInputBoxElement = document.querySelector("#urlInputContainer")
const leadUrlInputElement = document.querySelector("#leadUrlInput")
const addButtonElement = document.querySelector("#addButton")
const removeLinkElement = document.querySelector("#removeLink")

addButtonElement.addEventListener("click", () => {
    const newInput = document.createElement("input")
    newInput.type = "url"
    newInput.name = "links"
    newInput.placeholder = "Введіть посилання"
    newInput.classList.add("input", "url-input")
    
    const newInputBox = document.createElement("div")
    newInputBox.classList.add("url-input-box")
    newInputBox.appendChild(newInput)

    urlInputBoxElement.insertBefore(newInputBox, null)
    removeLinkElement.classList.remove("hidden")
})

removeLinkElement.addEventListener("click", () => {
    urlInputBoxElement.lastElementChild?.remove()
    if (urlInputBoxElement.childElementCount <= 1) {
        removeLinkElement.classList.add("hidden")
    }
})


// const addLink = document.querySelectorAll(".add-link")
// const removeLink = document.getElementById("removeLink")

// const urlInputContainerElement = document.querySelector("#urlInputContainer")

// const addButtonImageResourceElement = document.querySelector("#addButtonImageResource")
// const removeImageResourceElement = document.querySelector("#removeImageResource")

// function linkButtonEvent(buttonElement) {
//     buttonElement.addEventListener("click", () => {
//         removeLink.classList.remove("hidden")

//         const linkButtons = document.querySelectorAll(".add-link")
//         linkButtons.forEach((self) => {
//             self.remove()
//         })

//         const addButton = document.createElement("button")
//         addButton.classList.add("add-link")
//         addButton.classList.add("add-button")
//         addButton.type = "button"

//         addButtonImageResourceElement.classList.remove("hidden")
//         addButtonImageResourceElement.classList.add("add")
//         addButton.appendChild(addButtonImageResourceElement)

//         linkButtonEvent(addButton)

//         const linkBox = document.createElement("div")
//         linkBox.classList.add("url-input-box")

//         const newLink = document.createElement("input")
//         newLink.type = "url"
//         newLink.name = "links"
//         newLink.placeholder = "Введіть посилання"
//         newLink.classList.add("input", "url-input")

//         linkBox.appendChild(newLink)
//         linkBox.appendChild(addButton)
//         urlInputContainerElement.appendChild(linkBox)
//     })
// }

// addLink.forEach((self) => {
//     linkButtonEvent(self)
// })

// removeLink.addEventListener("click", ()=>{
//     const links = document.querySelectorAll("#urlInputContainer .url-input-box")

//     const linkButtons = document.querySelectorAll(".add-link")
//     linkButtons.forEach((self) => {
//         self.remove()
//     })

//     const addButton = document.createElement("button")
//     addButton.classList.add("add-link")
//     addButton.classList.add("add-button")
//     addButton.type = "button"
    
//     addButtonImageResourceElement.classList.remove("hidden")
//     addButtonImageResourceElement.classList.add("add")
//     addButton.appendChild(addButtonImageResourceElement)

//     linkButtonEvent(addButton)
    
//     if (links.length <= 2){
//         removeLink.classList.add("hidden")
//     }
//     links[links.length - 1].remove()
//     links[links.length - 2].appendChild(addButton)
// })

//                      Send form

document.addEventListener("DOMContentLoaded", ()=>{
    const createPostForm = document.querySelector('#createPostForm')
    
    sendingForm(createPostForm, (data) => {
        console.log(data)

        if (data.success) {
            window.location.reload()
        } else {
            console.log(data.errors)
        }
    })
})


const imageInput = document.querySelector("#imageInput")
const imageButton = document.querySelector("#addImage")
const imageContainer = document.querySelector(".image-container")
let listFiles = new DataTransfer()

imageButton.addEventListener("click", ()=>{
    imageInput.click()
})

imageInput.addEventListener("change", ()=>{
    for (const file of imageInput.files){
        listFiles.items.add(file)
    }
    imageInput.files = listFiles.files
    displayImages()
})

function displayImages(){
    imageContainer.innerHTML = "";
    Array.from(listFiles.files).forEach((file, index)=>{
        const container = document.createElement("div")
        container.classList.add("image")
        container.draggable = true
        
        const image = document.createElement("img")
        image.draggable = false
        image.id = 'imgElement'
        image.src = URL.createObjectURL(file)

        const removeImageResource =  document.querySelector("#removeImageResource")
        const deleteImage = removeImageResource.cloneNode(true)

        deleteImage.classList.remove('hidden')
        deleteImage.classList.add('public')

        const deleteBtn = document.createElement("button")
        deleteBtn.type = 'button'
        deleteBtn.classList.add('public-button')
        deleteBtn.id = "deleteButton"
        deleteBtn.appendChild(deleteImage)
        deleteBtn.addEventListener("click", ()=>{
            listFiles.items.remove(index)
            imageInput.files = listFiles.files
            displayImages() 
        })

        container.appendChild(image)
        container.appendChild(deleteBtn)
        imageContainer.appendChild(container)
    })
}

///       Image movement
let draggedElement = null;

imageContainer.addEventListener("dragstart", (e) => {
    const item = e.target.closest(".image");

    if (!item) return;

    draggedElement = item;
});

imageContainer.addEventListener("dragover", (e) => {
    e.preventDefault();
});

imageContainer.addEventListener("drop", (e) => {
    e.preventDefault();

    const target = e.target.closest(".image");

    if (!target || !draggedElement || target === draggedElement) return;

    const draggedIndex = [...imageContainer.children].indexOf(draggedElement);
    const targetIndex = [...imageContainer.children].indexOf(target);

    if (draggedIndex < targetIndex) {
        target.after(draggedElement);
    } else {
        target.before(draggedElement);
    }

    draggedElement = null;
});

imageContainer.addEventListener("dragend", () => {
    draggedElement = null;
});
