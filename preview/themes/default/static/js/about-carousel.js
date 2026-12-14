const carousel = document.querySelector("[data-about-carousel]");

if (!(carousel instanceof HTMLElement)) {
    throw new Error("About carousel markup was not found.");
}

const track = carousel.querySelector("[data-carousel-track]");
const previousButton = carousel.querySelector("[data-carousel-previous]");
const nextButton = carousel.querySelector("[data-carousel-next]");
const controls = carousel.querySelector("[data-carousel-controls]");
const markerNavigation = carousel.querySelector("[data-carousel-markers]");
const status = carousel.querySelector("[data-carousel-status]");
const slides = [...carousel.querySelectorAll("[data-carousel-slide]")];

if (
    !(track instanceof HTMLElement) ||
    !(previousButton instanceof HTMLButtonElement) ||
    !(nextButton instanceof HTMLButtonElement) ||
    !(controls instanceof HTMLElement) ||
    !(markerNavigation instanceof HTMLElement) ||
    !(status instanceof HTMLElement) ||
    slides.length < 2
) {
    throw new Error("About carousel markup is incomplete.");
}

const markers = slides.map((slide) => {
    if (!slide.id || !slide.dataset.markerName) {
        throw new Error("Each about carousel slide needs an id and marker name.");
    }

    const marker = document.createElement("button");
    marker.type = "button";
    marker.className = "about-carousel__marker";
    marker.setAttribute("aria-label", slide.dataset.markerName);
    marker.setAttribute("aria-controls", slide.id);
    markerNavigation.append(marker);
    return marker;
});

let activeIndex = -1;

function getVisibleSlideIndex() {
    const trackLeft = track.getBoundingClientRect().left;
    return slides.reduce((closestIndex, slide, index) => {
        const distance = Math.abs(slide.getBoundingClientRect().left - trackLeft);
        const closestDistance = Math.abs(
            slides[closestIndex].getBoundingClientRect().left - trackLeft,
        );
        return distance < closestDistance ? index : closestIndex;
    }, 0);
}

function updateControls(announce = false) {
    const index = getVisibleSlideIndex();
    const changed = index !== activeIndex;
    const focusedElement = document.activeElement;
    activeIndex = index;
    previousButton.disabled = index === 0;
    nextButton.disabled = index === slides.length - 1;

    markers.forEach((marker, markerIndex) => {
        if (markerIndex === index) {
            marker.setAttribute("aria-current", "true");
        } else {
            marker.removeAttribute("aria-current");
        }
    });

    if (focusedElement === previousButton && previousButton.disabled) {
        nextButton.focus({ preventScroll: true });
    } else if (focusedElement === nextButton && nextButton.disabled) {
        previousButton.focus({ preventScroll: true });
    }

    if (announce && changed) {
        status.textContent = `${slides[index].dataset.slideName}, Folie ${index + 1} von ${slides.length}`;
    }
}

function goToSlide(index) {
    const slide = slides[index];
    const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches
        ? "auto"
        : "smooth";
    const left = track.scrollLeft + slide.getBoundingClientRect().left - track.getBoundingClientRect().left;
    track.scrollTo({ left, behavior });

    if (index === activeIndex) {
        updateControls(true);
    }
}

previousButton.addEventListener("click", () => goToSlide(Math.max(0, activeIndex - 1)));
nextButton.addEventListener("click", () => goToSlide(Math.min(slides.length - 1, activeIndex + 1)));
markers.forEach((marker, index) => {
    marker.addEventListener("click", () => goToSlide(index));
});

if ("onscrollend" in track) {
    track.addEventListener("scrollend", () => updateControls(true));
} else {
    let scrollTimer;
    track.addEventListener(
        "scroll",
        () => {
            window.clearTimeout(scrollTimer);
            scrollTimer = window.setTimeout(() => updateControls(true), 120);
        },
        { passive: true },
    );
}

controls.hidden = false;
markerNavigation.hidden = false;
carousel.classList.add("is-enhanced");
updateControls();
