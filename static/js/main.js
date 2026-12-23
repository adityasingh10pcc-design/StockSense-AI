
// Wait until the page has loaded
document.addEventListener("DOMContentLoaded", () => {

    // Find all feature cards
    const cards = document.querySelectorAll(".feature-card");

    // Reveal cards when they enter the screen
    const observer = new IntersectionObserver(
        (entries) => {

            entries.forEach((entry) => {

                if (entry.isIntersecting) {

                    entry.target.style.opacity = "1";
                    entry.target.style.transform = "translateY(0)";

                    observer.unobserve(entry.target);
                }

            });

        },
        {
            threshold: 0.15
        }
    );

    cards.forEach((card) => {

        card.style.opacity = "0";
        card.style.transform = "translateY(25px)";
        card.style.transition = "opacity 0.7s ease, transform 0.7s ease";

        observer.observe(card);

    });

});
