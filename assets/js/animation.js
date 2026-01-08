
// animation here custm

document.addEventListener('DOMContentLoaded', function () {
    const fadeUpElements = document.querySelectorAll('.fade-up');
    let lastScrollTop = 0; 
    const threshold = 50; 

    function checkVisibility() {
        fadeUpElements.forEach(function (element) {
            const rect = element.getBoundingClientRect();
            const currentScroll = window.scrollY || window.pageYOffset;

           
            if (rect.top <= window.innerHeight - threshold && rect.bottom >= threshold) {
                element.classList.add('fade-up-visible');
            } else {
                element.classList.remove('fade-up-visible');
            }

           
            if (currentScroll < lastScrollTop && rect.top > window.innerHeight) {
                element.classList.remove('fade-up-visible');
            }

            lastScrollTop = currentScroll; 
        });
    }

    window.addEventListener('scroll', checkVisibility);
    checkVisibility(); 
});

document.addEventListener('DOMContentLoaded', function () {
    const fadeRightElements = document.querySelectorAll('.fade-right');
    let lastScrollTop = 0; 
    const threshold = 50;  

    function checkVisibility() {
        fadeRightElements.forEach(function (element) {
            const rect = element.getBoundingClientRect();
            const currentScroll = window.scrollY || window.pageYOffset;

            if (rect.top <= window.innerHeight - threshold && rect.bottom >= threshold) {
                element.classList.add('fade-right-visible');
            } else {
                element.classList.remove('fade-right-visible');
            }

            if (currentScroll < lastScrollTop && rect.top > window.innerHeight) {
                element.classList.remove('fade-right-visible');
            }

            lastScrollTop = currentScroll;
        });
    }

    window.addEventListener('scroll', checkVisibility);
    checkVisibility(); 
});

document.addEventListener('DOMContentLoaded', function () {
    const fadeLeftElements = document.querySelectorAll('.fade-left');
    let lastScrollTop = 0; 
    const threshold = 50;  

    function checkVisibility() {
        fadeLeftElements.forEach(function (element) {
            const rect = element.getBoundingClientRect();
            const currentScroll = window.scrollY || window.pageYOffset;

            
            if (rect.top <= window.innerHeight - threshold && rect.bottom >= threshold) {
                element.classList.add('fade-left-visible');
            } else {
                element.classList.remove('fade-left-visible');
            }

            
            if (currentScroll < lastScrollTop && rect.top > window.innerHeight) {
                element.classList.remove('fade-left-visible');
            }

            lastScrollTop = currentScroll;
        });
    }

    window.addEventListener('scroll', checkVisibility);
    checkVisibility(); 
});

