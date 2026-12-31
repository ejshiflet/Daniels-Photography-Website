const items = document.querySelectorAll('#carousel, .faq-container, .category-nav, .about-text, .image-frame, .about-photo, .about-simple, #contact, .gallery-item, footer');

items.forEach((item) => item.classList.add('reveal'));

window.addEventListener('load', () => {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('show'), 10);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  items.forEach((item) => observer.observe(item));
});