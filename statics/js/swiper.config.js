document.addEventListener("DOMContentLoaded", () => {
    if (typeof Swiper === "undefined") {
        console.warn("Swiper is not loaded.");
        return;
    }

    const swiper = new Swiper(".swiper", {
        // حالت پیش‌فرض برای موبایل
        slidesPerView: 1,
        spaceBetween: 16,

        // حرکت نرم
        speed: 800,

        // حرکت خودکار
        autoplay: {
            delay: 3000,
            disableOnInteraction: false,
            pauseOnMouseEnter: true,
        },

        // حرکت بی‌نهایت
        loop: true,

        // Navigation
        navigation: {
            nextEl: ".swiper-button-next",
            prevEl: ".swiper-button-prev",
        },

        // Pagination
        pagination: {
            el: ".swiper-pagination",
            clickable: true,
        },

        // Responsive
        breakpoints: {
            640: {
                slidesPerView: 1,
                spaceBetween: 20,
            },

            1024: {
                slidesPerView: 2,
                spaceBetween: 24,
            },

            1280: {
                slidesPerView: 3,
                spaceBetween: 24,
            },
        },
    });
});