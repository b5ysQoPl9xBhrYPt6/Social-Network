const removeFriendModal = document.querySelector("#removeFriendModal")
const resetFriendBtn = document.querySelector("#resetFriendModal")
const removeInputId = document.querySelector("#removeInputId")
const removeInputType = document.querySelector("#removeInputType")

function createDeleteButtonEvent(){
    const deleteButtons = document.querySelectorAll(".delete-button")
    deleteButtons.forEach((btn)=>{
        if (btn.dataset.hasEvent != "True"){
            btn.addEventListener("click", ()=>{
                removeFriendModal.removeAttribute("style")
                removeInputId.value = btn.closest(".user").dataset.id
                removeInputType.value = btn.dataset.type
            })
            btn.dataset.hasEvent = "True"
        }
    })
}

createDeleteButtonEvent()

resetFriendBtn.addEventListener("click", ()=>{
    removeFriendModal.setAttribute("style", "display: none;")
})

removeFriendModal.addEventListener("click", (event)=>{
    if (event.target == removeFriendModal){
        removeFriendModal.setAttribute("style", "display: none;")
    }
})

removeFriendModal.setAttribute("style", "display: none;")