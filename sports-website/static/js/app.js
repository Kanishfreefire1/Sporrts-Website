window.addEventListener("load", () => {

```
// Carousel
let slides = document.querySelectorAll(".slide");
let index = 0;

setInterval(() => {
    if(slides.length > 0){
        slides[index].classList.remove("active");
        index = (index + 1) % slides.length;
        slides[index].classList.add("active");
    }
}, 3000);

// Search
const searchInput = document.getElementById("searchInput");

if(searchInput){
    searchInput.addEventListener("keyup", () => {
        let filter = searchInput.value.toLowerCase();
        document.querySelectorAll(".card").forEach(card => {
            let text = card.innerText.toLowerCase();
            card.style.display = text.includes(filter) ? "block" : "none";
        });
    });
}

// Tabs filter
const tabs = document.querySelectorAll(".tab");

tabs.forEach(tab => {
    tab.addEventListener("click", () => {

        document.querySelector(".tab.active").classList.remove("active");
        tab.classList.add("active");

        const filter = tab.dataset.filter;

        document.querySelectorAll(".card").forEach(card => {
            const sport = card.dataset.sport;

            if(filter === "all" || sport === filter){
                card.style.display = "block";
            } else {
                card.style.display = "none";
            }
        });

    });
});
```

});

