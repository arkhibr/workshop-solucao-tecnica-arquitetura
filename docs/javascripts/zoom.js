/* Zoom das imagens: clique abre a figura ampliada; clique fora ou Esc fecha.
   Substitui o plugin mkdocs-glightbox, que não existe no Zensical. Usa a
   biblioteca GLightbox (a mesma do plugin), carregada pelo zensical.toml.
   Cada imagem do conteúdo ganha um link para si mesma, e o GLightbox é
   reiniciado a cada página, porque a navegação instantânea troca o conteúdo
   sem recarregar. */
let lightbox = null;

function prepararZoom() {
  if (typeof GLightbox === "undefined") return;
  document.querySelectorAll(".md-content img").forEach((img) => {
    if (img.closest("a, .glightbox") || img.classList.contains("twemoji")) return;
    const link = document.createElement("a");
    link.className = "glightbox";
    link.href = img.currentSrc || img.src;
    link.setAttribute("data-type", "image");
    link.setAttribute("data-effect", "zoom");
    link.setAttribute("data-zoomable", "true");
    link.setAttribute("data-draggable", "true");
    if (img.alt) link.setAttribute("aria-label", "Ampliar imagem: " + img.alt);
    img.parentNode.insertBefore(link, img);
    link.appendChild(img);
  });
  if (lightbox) lightbox.destroy();
  lightbox = GLightbox({ selector: ".glightbox", touchNavigation: true, loop: false });
}

document$.subscribe(prepararZoom);
