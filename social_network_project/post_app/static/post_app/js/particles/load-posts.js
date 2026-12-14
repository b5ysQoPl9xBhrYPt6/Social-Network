let page = 0

const postLoaderLineElement = document.querySelector("#postLoaderLine")
const content = document.querySelector("#contentBlock")
const postListElement = document.querySelector("#postList")

const url = window.location.pathname + window.location.search

const observer = new IntersectionObserver(async (entries) => {
    if (entries[0].isIntersecting) {
        // alert(page)
        page += 1
        
        const response = await fetch(
            !(url.includes("id")) ? `/posts/?page=${page}` : `${url}&page=${page}`, {
                headers: {"X-Requested-With": "XMLHttpRequest"}
            }
        )
        const data = await response.json()

        if (data.success) {
            postLoaderLineElement.insertAdjacentHTML('beforebegin', data.html)
        } else {
            observer.disconnect()
        }
    }
}, { root: content, rootMargin: '200px' })

observer.observe(postLoaderLineElement)