const pageKey = document.body.dataset.page;
const BRAND_LOGO_SRC = new URL("assets/img/img_brand/bei-logo-nuevo.jpg", document.baseURI).href;

function isLocalPreview() {
  return ["localhost", "127.0.0.1", "::1"].includes(window.location.hostname)
    || window.location.hostname.endsWith(".trycloudflare.com")
    || new URLSearchParams(window.location.search).get("preview") === "1"
    || window.location.protocol.includes("file");
}

function element(tagName, className, text) {
  const node = document.createElement(tagName);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

async function loadComponent(targetId, path) {
  const target = document.getElementById(targetId);
  const response = await fetch(path, { cache: "no-cache" });
  if (!response.ok) throw new Error(`No se pudo cargar ${path} (${response.status}).`);
  target.innerHTML = await response.text();
  for (const logo of target.querySelectorAll("[data-brand-logo]")) {
    logo.src = BRAND_LOGO_SRC;
  }
}

function renderContact(contact, target, introduction) {
  if (!contact) return;

  const layout = element("div", "contact-layout");
  const overview = element("section", "contact-overview");
  overview.setAttribute("aria-labelledby", "contact-overview-title");
  overview.append(
    element("p", "eyebrow", "British English Institute"),
    element("h2", "", "ConectÃ¡ con BEI")
  );
  overview.querySelector("h2").id = "contact-overview-title";
  if (introduction) overview.append(element("p", "contact-introduction", introduction));

  const channels = [
    {
      label: "WhatsApp",
      detail: "Escribinos directamente",
      href: whatsappUrl,
      icon: '<svg viewBox="0 0 24 24"><path d="M20.2 11.7a8.1 8.1 0 0 1-12 7.1L3 20l1.2-5A8.1 8.1 0 1 1 20.2 11.7Z"/><path d="M8.2 7.8c.2-.4.4-.4.7-.4h.5c.2 0 .4.1.5.4l.8 1.8c.1.2.1.4-.1.6l-.6.7c-.2.2-.2.4 0 .6.4.8 1.1 1.5 1.9 1.9.2.1.4.1.6-.1l.8-.9c.2-.2.4-.2.6-.1l1.7.8c.3.1.4.3.3.6-.1.7-.4 1.3-1 1.6-.5.3-1.1.4-1.8.2-1.1-.3-2.4-1-3.6-2.1-1-.9-1.8-2.1-2.1-3.1-.3-.8-.1-1.7.4-2.5Z"/></svg>'
    },
    {
      label: "Facebook",
      detail: "Novedades y momentos BEI",
      href: "https://www.facebook.com/beiBritishEnglishInstitute/",
      icon: '<svg viewBox="0 0 24 24"><path d="M13.5 21v-8h2.7l.4-3h-3.1V8.1c0-.9.3-1.5 1.6-1.5h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3V10H7.3v3h2.8v8h3.4Z"/></svg>'
    },
    {
      label: "Instagram",
      detail: "Fotos y actividades de BEI",
      href: "https://www.instagram.com/bei_ingles/",
      icon: '<svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.7"/><circle class="icon-fill" cx="17.7" cy="6.8" r="1"/></svg>'
    },
    {
      label: "Email",
      detail: contact.email,
      href: `mailto:${contact.email}`,
      icon: '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg>'
    },
    {
      label: "TelÃ©fono",
      detail: contact.phone,
      href: `tel:+54${contact.phone.replace(/\D/g, "")}`,
      icon: '<svg viewBox="0 0 24 24"><path d="M7 3h10v18H7z"/><path d="M10 6h4m-3 12h2"/></svg>'
    },
    {
      label: "DirecciÃ³n",
      detail: contact.address,
      href: `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(contact.address)}`,
      icon: '<svg viewBox="0 0 24 24"><path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/></svg>'
    }
  ];
  const channelGrid = element("div", "contact-channel-grid");
  channelGrid.setAttribute("aria-label", "Redes y medios de contacto");
  for (const channel of channels) {
    const link = element("a", `contact-channel contact-channel-${channel.label.toLowerCase()}`);
    link.href = channel.href;
    link.setAttribute("aria-label", `${channel.label}: ${channel.detail}`);
    if (!channel.href.startsWith("mailto:") && !channel.href.startsWith("tel:")) {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    const icon = element("span", "contact-channel-icon");
    icon.setAttribute("aria-hidden", "true");
    icon.innerHTML = channel.icon;
    const copy = element("span", "contact-channel-copy");
    copy.append(element("strong", "", channel.label), element("span", "", channel.detail));
    link.append(icon, copy, element("span", "contact-channel-arrow", "â†—"));
    channelGrid.append(link);
  }
  overview.append(channelGrid);

  const mapCard = element("section", "contact-map");
  mapCard.setAttribute("aria-labelledby", "contact-map-title");
  mapCard.append(
    element("p", "eyebrow", "CÃ³mo llegar"),
    element("h2", "", "VisitÃ¡ nuestro instituto")
  );
  const mapTitle = mapCard.querySelector("h2");
  mapTitle.id = "contact-map-title";
  mapCard.append(element("p", "contact-map-address", contact.address));

  const map = element("iframe");
  map.src = `https://maps.google.com/maps?q=${encodeURIComponent(contact.address)}&output=embed`;
  map.title = `Mapa de British English Institute en ${contact.address}`;
  map.loading = "lazy";
  map.referrerPolicy = "no-referrer-when-downgrade";
  mapCard.append(map);

  const directions = element("a", "contact-map-directions", "Abrir indicaciones en Google Maps â†—");
  directions.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(contact.address)}`;
  directions.target = "_blank";
  directions.rel = "noopener noreferrer";
  mapCard.append(directions);

  layout.append(overview, mapCard);
  target.append(layout);
}

function renderFeaturedResource(target) {
  const section = element("section", "featured-resource");
  section.setAttribute("aria-labelledby", "featured-resource-title");
  section.append(
    element("p", "eyebrow", "Recurso interactivo destacado"),
    element("h2", "", "London Presentation"),
    element("p", "featured-resource-intro", "RecorrÃ© Londres y practicÃ¡ inglÃ©s con esta presentaciÃ³n interactiva.")
  );
  section.querySelector("h2").id = "featured-resource-title";

  const frame = element("iframe", "featured-resource-frame");
  frame.src = "https://view.genially.com/5f8dd9751b88c70d222cfb6e";
  frame.title = "PresentaciÃ³n interactiva en inglÃ©s: London Presentation";
  frame.loading = "eager";
  frame.allow = "fullscreen";
  section.append(frame);

  const link = element("a", "featured-resource-link", "Abrir la presentaciÃ³n en una pestaÃ±a nueva â†—");
  link.href = frame.src;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  section.append(link);
  target.append(section);
}

function setSeasonalCursor() {
  const month = new Date().getMonth();
  const preview = new URLSearchParams(window.location.search).get("cursor");
  delete document.body.dataset.season;
  if (preview === "christmas" || preview === "halloween") {
    document.body.dataset.season = preview;
  } else if (month === 9) {
    document.body.dataset.season = "halloween";
  } else if (month === 11) {
    document.body.dataset.season = "christmas";
  }
}

const whatsappUrl = "https://api.whatsapp.com/send?phone=5491165629333&text=Hola,%20me%20contacto%20desde%20la%20web%20de%20BEI";

const pagePresentations = {
  "quienes-somos": {
    action: "ConocÃ© los cursos",
    destination: "cursos.html",
    photoNote: "Un lugar para aprender, compartir y crecer.",
    fallbackTitle: "El inglÃ©s abre puertas"
  },
  cursos: {
    action: "Ver nuestra metodologÃ­a",
    destination: "metodologia.html",
    photoNote: "Un curso a tu medida, en cada etapa.",
    highlights: [["01", "Kids"], ["02", "Adolescents"], ["03", "Adults"]]
  },
  recursos: {
    action: "Ver cursos",
    destination: "cursos.html",
    photoNote: "Elegimos libros y actividades para que practiques en cada clase.",
    highlights: [["Aâ€“Z", "Booklets"], ["â–¤", "Readers"], ["â–¶", "Audio y video"], ["âœŽ", "GramÃ¡tica"]]
  },
  metodologia: {
    action: "Conocer los cursos",
    destination: "cursos.html",
    photoNote: "Aprendemos, practicamos y comunicamos con confianza.",
    highlights: [["01", "Aprendemos"], ["02", "Practicamos"], ["03", "Comunicamos"]]
  },
  contactenos: {
    action: "Escribinos por WhatsApp",
    destination: whatsappUrl,
    photoNote: "Estamos para escucharte y ayudarte a encontrar una respuesta.",
    fallbackTitle: "Estamos para ayudarte",
    highlights: [["WA", "WhatsApp"], ["â˜Ž", "TelÃ©fono"], ["@", "Email"], ["âŒ–", "Buenos Aires"]]
  },
  horarios: {
    action: "Consultar vacantes",
    destination: "contactenos.html",
    photoNote: "Buscamos juntos el horario que mejor se adapte a tu semana.",
    fallbackTitle: "Tu horario, tu ritmo",
    highlights: [["Lâ€“M", "Lunes y miÃ©rcoles"], ["Mâ€“J", "Martes y jueves"], ["ON", "Online"], ["2027", "Horarios del ciclo"]]
  }
};

const sectionHeadings = {
  cursos: ["Cursos por edad y nivel", "EncontrÃ¡ el recorrido ideal para vos."],
  recursos: ["Lo que usamos para aprender", "Elegimos libros, lecturas, audio y video para acompaÃ±ar cada nivel."],
  metodologia: ["Aprendemos paso a paso", "Practicamos, evaluamos tus avances y te ayudamos a seguir creciendo."],
  contactenos: ["Estamos para ayudarte", "ElegÃ­ el canal que te resulte mÃ¡s cÃ³modo para hablar con BEI."],
  horarios: ["ElegÃ­ el horario que te sirve", "Consultanos por dÃ­as, turnos y vacantes para el ciclo 2027."]
};

function renderHeroVisual(page, mediaResult) {
  const visual = document.getElementById("hero-visual");
  visual.replaceChildren();
  const presentation = pagePresentations[pageKey];

  const media = mediaResult?.data;
  const images = media?.images?.[pageKey] || media?.images || [];
  const featuredImage = images[0];

  if (featuredImage) {
    const figure = element("figure", "hero-photo");
    const image = element("img");
    image.src = new URL(featuredImage.src, mediaResult.baseUrl).href;
    image.alt = "Actividades de British English Institute";
    image.loading = "eager";
    image.fetchPriority = "high";
    figure.append(image);

    const caption = element("figcaption", "hero-photo-note");
    caption.append(element("span", "", "âœ¦"), element("strong", "", presentation.photoNote));
    figure.append(caption);
    visual.append(figure);
    return;
  }

  const art = element("div", "hero-art");
  art.append(element("span", "hero-art-halo"));
  const card = element("div", "hero-art-card");
  card.append(
    element("p", "", "ENGLISH FOR EVERY AGE"),
    element("strong", "", presentation.fallbackTitle || page.title),
    element("span", "", "Aprender Â· Practicar Â· Avanzar")
  );
  const letter = element("span", "hero-art-letter", "A");
  letter.append(element("small", "", "a"));
  card.append(letter);
  art.append(
    element("span", "hero-sticker hero-sticker-top", "HELLO!"),
    card,
    element("span", "hero-sticker hero-sticker-bottom", "Letâ€™s learn!")
  );
  visual.append(art);
}

function renderSpacesCarousel(target, spaces) {
  if (!spaces?.cards?.length) return;

  const section = element("section", "spaces-showcase");
  section.setAttribute("aria-labelledby", "spaces-title");
  const heading = element("div", "content-section-heading");
  heading.append(
    element("p", "eyebrow", "Cuidado en cada detalle"),
    element("h2", "", spaces.title),
    element("p", "", spaces.intro)
  );
  heading.querySelector("h2").id = "spaces-title";

  const ticker = element("div", "spaces-ticker");
  ticker.setAttribute("role", "region");
  ticker.setAttribute("aria-roledescription", "cinta en movimiento");
  ticker.setAttribute("aria-label", "Detalles de nuestros espacios");
  const track = element("div", "spaces-ticker-track");
  const cards = element("div", "spaces-ticker-group");
  const visualCopy = element("div", "spaces-ticker-group spaces-ticker-copy");
  visualCopy.setAttribute("aria-hidden", "true");

  for (const item of spaces.cards) {
    const card = element("details", "spaces-ticker-card");
    const summary = element("summary");
    summary.append(
      element("span", "spaces-ticker-icon", item.icon),
      element("span", "spaces-ticker-title", item.title),
      element("span", "spaces-ticker-expand", "+")
    );
    card.append(summary, element("p", "", item.text));
    cards.append(card);

    const copy = element("article", "spaces-ticker-card");
    copy.append(
      element("span", "spaces-ticker-icon", item.icon),
      element("span", "spaces-ticker-title", item.title)
    );
    visualCopy.append(copy);
  }
  track.append(cards, visualCopy);
  ticker.append(track);

  let paused = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const toggle = element("button", "spaces-ticker-toggle");
  toggle.type = "button";
  const updateMotion = () => {
    const expanded = cards.querySelector("details[open]") !== null;
    section.dataset.paused = String(paused || expanded);
    toggle.textContent = paused ? "Reanudar movimiento" : "Pausar movimiento";
    toggle.setAttribute("aria-pressed", String(paused));
  };
  for (const card of cards.querySelectorAll("details")) {
    card.addEventListener("toggle", updateMotion);
  }
  toggle.addEventListener("click", () => {
    paused = !paused;
    updateMotion();
  });

  updateMotion();
  section.append(heading, ticker, toggle);
  target.append(section);
}

function renderMethodology(target, methodology) {
  if (!methodology) return;

  const section = element("section", "learning-experience");
  const blocksHeading = element("div", "content-section-heading");
  blocksHeading.append(
    element("p", "eyebrow", "Aprender haciendo"),
    element("h2", "", "El idioma se aprende viviÃ©ndolo"),
    element("p", "", "Cada clase es una oportunidad para escuchar, hablar, descubrir y poner en prÃ¡ctica lo aprendido.")
  );
  const introLayout = element("div", "methodology-intro-layout");
  const introCopy = element("div", "methodology-intro-copy");
  introCopy.append(blocksHeading);
  introLayout.append(introCopy);
  const blocks = element("div", "methodology-block-grid");
  for (const [index, item] of methodology.blocks.entries()) {
    const card = element("article", "methodology-block");
    card.append(
      element("span", "methodology-icon", item.icon),
      element("span", "methodology-number", String(index + 1).padStart(2, "0")),
      element("h3", "", item.title),
      element("p", "", item.text)
    );
    blocks.append(card);
  }
  const groupSize = element("aside", "methodology-group-callout");
  const groupSizeCopy = element("div", "");
  groupSizeCopy.append(
    element("p", "eyebrow", "AcompaÃ±amiento cercano"),
    element("h3", "", "Grupos limitados"),
    element("p", "", methodology.groupSize)
  );
  groupSize.append(element("span", "methodology-group-size-number", "10"), groupSizeCopy);
  section.append(introLayout, blocks, groupSize);

  const journey = element("section", "learning-journey");
  journey.setAttribute("aria-labelledby", "learning-journey-title");
  const journeyHeading = element("div", "content-section-heading");
  journeyHeading.append(
    element("p", "eyebrow", "Una metodologÃ­a que se adapta al alumno"),
    element("h2", "", "Aprendemos, practicamos y comunicamos")
  );
  journeyHeading.querySelector("h2").id = "learning-journey-title";

  const tabs = element("div", "learning-step-tabs");
  tabs.setAttribute("role", "tablist");
  tabs.setAttribute("aria-label", "Etapas del aprendizaje");
  const panel = element("div", "learning-step-panel");
  panel.id = "learning-step-panel";
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-live", "polite");
  const stepTabs = methodology.steps.map((step, index) => {
    const button = element("button", "learning-step-tab", `${String(index + 1).padStart(2, "0")} â€” ${step.title}`);
    button.type = "button";
    button.id = `learning-step-${index + 1}`;
    button.setAttribute("role", "tab");
    button.setAttribute("aria-controls", panel.id);
    button.setAttribute("aria-selected", String(index === 0));
    button.tabIndex = index === 0 ? 0 : -1;
    button.addEventListener("click", () => selectStep(index));
    button.addEventListener("keydown", (event) => {
      const direction = event.key === "ArrowRight" ? 1 : event.key === "ArrowLeft" ? -1 : 0;
      if (direction || event.key === "Home" || event.key === "End") {
        event.preventDefault();
        const nextIndex = event.key === "Home"
          ? 0
          : event.key === "End"
            ? stepTabs.length - 1
            : (index + direction + stepTabs.length) % stepTabs.length;
        stepTabs[nextIndex].focus();
        selectStep(nextIndex);
      }
    });
    tabs.append(button);
    return button;
  });
  function selectStep(index) {
    for (const [tabIndex, tab] of stepTabs.entries()) {
      const selected = tabIndex === index;
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
    }
    panel.setAttribute("aria-labelledby", stepTabs[index].id);
    panel.replaceChildren(
      element("span", "methodology-number", `0${index + 1}`),
      element("h3", "", methodology.steps[index].title),
      element("p", "", methodology.steps[index].text)
    );
  }
  panel.setAttribute("aria-labelledby", stepTabs[0]?.id || "learning-step-1");
  selectStep(0);

  const cycle = element("p", "learning-cycle", "Aprender â†’ Practicar â†’ Comunicar â†’ Avanzar");
  journey.append(journeyHeading, tabs, panel, cycle);

  const progress = element("section", "learning-progress");
  progress.setAttribute("aria-labelledby", "learning-progress-title");
  const progressHeading = element("div", "content-section-heading");
  progressHeading.append(
    element("p", "eyebrow", "Tu progreso, paso a paso"),
    element("h2", "", "Evaluamos para saber cÃ³mo acompaÃ±arte mejor"),
    element("p", "", "Evaluamos para avanzar, no solamente para poner una nota.")
  );
  progressHeading.querySelector("h2").id = "learning-progress-title";
  const progressGrid = element("div", "learning-progress-grid");
  for (const item of methodology.evaluation) {
    const card = element("article", "learning-progress-card");
    card.append(
      element("span", "methodology-icon", item.icon),
      element("h3", "", item.title),
      element("p", "", item.text)
    );
    progressGrid.append(card);
  }
  progress.append(progressHeading, progressGrid);

  const closingCard = element("aside", "learning-closing-card");
  const closing = element("p", "learning-closing", methodology.closing);
  const finalThought = element("p", "learning-final-thought", "Porque aprender un idioma no consiste solamente en saberlo. Consiste en poder usarlo.");
  closingCard.append(closing, finalThought);
  section.append(journey, progress, closingCard);
  target.append(section);
}

function renderCourseExplorer(target, page) {
  const [title, description] = sectionHeadings.cursos;
  const heading = element("div", "content-section-heading course-explorer-heading");
  heading.append(
    element("p", "eyebrow", page.label),
    element("h2", "", title),
    element("p", "", description)
  );
  target.append(heading);

  const stages = [
    { id: "kids", label: "Kids", groups: [page.groups[0]] },
    { id: "adolescents", label: "Adolescents", groups: [page.groups[1]] },
    { id: "adults-cambridge", label: "Adults & Cambridge", groups: [page.groups[2], page.groups[3]] }
  ].map((stage) => ({ ...stage, groups: stage.groups.filter(Boolean) }))
    .filter((stage) => stage.groups.length > 0);
  const explorer = element("section", "course-explorer");
  explorer.setAttribute("aria-label", "Cursos por edad y nivel");
  const tabs = element("div", "course-stage-tabs");
  tabs.setAttribute("role", "tablist");
  tabs.setAttribute("aria-label", "ElegÃ­ una etapa");
  const panels = [];
  const buttons = [];

  for (const [stageIndex, stage] of stages.entries()) {
    const button = element("button", "course-stage-tab", stage.label);
    button.type = "button";
    button.id = `course-tab-${stage.id}`;
    button.setAttribute("role", "tab");
    button.setAttribute("aria-controls", stage.id);
    tabs.append(button);
    buttons.push(button);

    const panel = element("section", "course-stage-panel");
    panel.id = stage.id;
    panel.setAttribute("role", "tabpanel");
    panel.setAttribute("aria-labelledby", button.id);
    panel.hidden = stageIndex !== 0;

    let levelNumber = 0;
    for (const [groupIndex, group] of stage.groups.entries()) {
      const levelGroup = element("div", "course-level-group");
      levelGroup.dataset.track = stage.id === "adults-cambridge"
        ? groupIndex === 0 ? "adults" : "cambridge"
        : stage.id;
      if (stage.groups.length > 1) {
        levelGroup.append(element("h3", "course-level-group-title", group.title));
      }
      const grid = element("div", "course-level-grid");
      for (const item of group.items || []) {
        levelNumber += 1;
        const card = element("article", "course-level-card");
        card.id = `course-level-${stage.id}-${groupIndex + 1}-${levelNumber}`;
        card.append(element("span", "course-level-index", String(levelNumber).padStart(2, "0")));
        card.append(element("h3", "", item));
        grid.append(card);
      }
      levelGroup.append(grid);
      panel.append(levelGroup);
    }
    panels.push(panel);
  }

  function selectStage(index) {
    for (const [tabIndex, button] of buttons.entries()) {
      const selected = tabIndex === index;
      button.setAttribute("aria-selected", String(selected));
      button.tabIndex = selected ? 0 : -1;
      panels[tabIndex].hidden = !selected;
    }
  }

  buttons.forEach((button, index) => {
    button.addEventListener("click", () => selectStage(index));
    button.addEventListener("keydown", (event) => {
      const direction = event.key === "ArrowRight" ? 1 : event.key === "ArrowLeft" ? -1 : 0;
      if (direction || event.key === "Home" || event.key === "End") {
        event.preventDefault();
        const nextIndex = event.key === "Home"
          ? 0
          : event.key === "End"
            ? buttons.length - 1
            : (index + direction + buttons.length) % buttons.length;
        buttons[nextIndex].focus();
        selectStage(nextIndex);
      }
    });
  });

  const hash = window.location.hash.slice(1);
  const hashStage = stages.findIndex((stage) => hash === stage.id || hash.startsWith(`course-level-${stage.id}-`));
  const initialStage = hashStage >= 0 ? hashStage : 0;
  selectStage(initialStage);
  explorer.append(tabs, ...panels);
  target.append(explorer);

  if (hash.startsWith("course-level-")) {
    window.requestAnimationFrame(() => document.getElementById(hash)?.scrollIntoView({ block: "center" }));
  }

  const benefits = page.groups[4];
  if (!benefits?.items?.length) return;
  const benefitsSection = element("section", "course-benefits");
  benefitsSection.id = "course-benefits";
  benefitsSection.setAttribute("aria-labelledby", "course-benefits-title");
  const benefitsHeading = element("div", "content-section-heading");
  benefitsHeading.append(
    element("p", "eyebrow", "La experiencia BEI"),
    element("h2", "", benefits.title)
  );
  benefitsHeading.querySelector("h2").id = "course-benefits-title";
  if (benefits.text) benefitsHeading.append(element("p", "", benefits.text));
  const icons = ["ðŸ“˜", "ðŸ…", "ðŸ’»", "ðŸ¤", "ðŸŒ¿", "ðŸŽ­", "âš¡", "ðŸŽ¨", "âœ¨", "ðŸ“ˆ", "â˜•"];
  const grid = element("div", "course-benefit-grid");
  benefits.items.forEach((item, index) => {
    const card = element("article", "course-benefit-card");
    card.append(element("span", "course-benefit-icon", icons[index % icons.length]));
    card.append(element("h3", "", item));
    grid.append(card);
  });
  benefitsSection.append(benefitsHeading, grid);
  target.append(benefitsSection);
}

function renderPageContent(page, mediaResult) {
  const hero = document.getElementById("page-hero");
  hero.append(
    element("p", "eyebrow", page.eyebrow),
    element("h1", "", page.title),
    element("p", "hero-intro", page.intro)
  );
  if (pageKey === "quienes-somos" && page.accreditation) {
    hero.append(element("p", "hero-accreditation", page.accreditation));
  }

  const actions = element("div", "hero-actions");
  const whatsapp = element("a", "button");
  whatsapp.href = pagePresentations[pageKey].destination.startsWith("http")
    ? pagePresentations[pageKey].destination
    : whatsappUrl;
  whatsapp.target = "_blank";
  whatsapp.rel = "noopener noreferrer";
  const whatsappIcon = element("span", "button-whatsapp-icon");
  whatsappIcon.setAttribute("aria-hidden", "true");
  whatsappIcon.innerHTML = '<svg viewBox="0 0 24 24"><path d="M20.2 11.7a8.1 8.1 0 0 1-12 7.1L3 20l1.2-5A8.1 8.1 0 1 1 20.2 11.7Z"/><path d="M8.2 7.8c.2-.4.4-.4.7-.4h.5c.2 0 .4.1.5.4l.8 1.8c.1.2.1.4-.1.6l-.6.7c-.2.2-.2.4 0 .6.4.8 1.1 1.5 1.9 1.9.2.1.4.1.6-.1l.8-.9c.2-.2.4-.2.6-.1l1.7.8c.3.1.4.3.3.6-.1.7-.4 1.3-1 1.6-.5.3-1.1.4-1.8.2-1.1-.3-2.4-1-3.6-2.1-1-.9-1.8-2.1-2.1-3.1-.3-.8-.1-1.7.4-2.5Z"/></svg>';
  const whatsappLabel = pageKey === "contactenos" ? "Escribinos por WhatsApp" : "Hablemos por WhatsApp";
  whatsapp.append(
    whatsappIcon,
    element("span", "", whatsappLabel),
    element("span", "button-arrow", "â†—")
  );
  actions.append(whatsapp);

  const coursesLink = element("a", "button button-secondary", pagePresentations[pageKey].action);
  coursesLink.href = pagePresentations[pageKey].destination;
  if (pagePresentations[pageKey].destination.startsWith("http")) {
    coursesLink.href = "cursos.html";
    coursesLink.textContent = "Descubrir cursos";
  }
  actions.append(coursesLink);
  hero.append(actions);
  renderHeroVisual(page, mediaResult);
  document.querySelector(".hero").dataset.theme = pageKey;

  const content = document.getElementById("page-content");
  if (pageKey === "recursos") renderFeaturedResource(content);

  if (pageKey === "quienes-somos") {
    const prose = element("section", "home-intro home-why-section");
    prose.setAttribute("aria-label", "ConocÃ© British English Institute");
    const heading = element("div", "home-why-heading");
    heading.append(
      element("p", "eyebrow", "Aprender inglÃ©s en BEI"),
      element("h2", "", "Â¿Por quÃ© elegirnos?")
    );
    const reasons = [
      ["ðŸ“š", "Lecturas y recursos para descubrir", page.paragraphs?.[0]],
      ["ðŸŒ", "InglÃ©s para comunicarte con el mundo", page.paragraphs?.[1]]
    ].filter((reason) => reason[2]);
    const reasonGrid = element("div", "home-why-grid");
    reasons.forEach(([icon, title, text], index) => {
      const card = element("article", "home-why-card");
      card.dataset.tone = String(index);
      card.append(
        element("span", "home-why-icon", icon),
        element("h3", "", title),
        element("p", "", text)
      );
      reasonGrid.append(card);
    });
    if (page.email && page.emailCta) {
      const emailLink = element("a", "card-link", page.emailCta);
      emailLink.href = `mailto:${page.email}`;
      emailLink.append(element("span", "", " â†—"));
      emailLink.classList.add("home-email-link");
      prose.append(heading, reasonGrid, emailLink);
    } else {
      prose.append(heading, reasonGrid);
    }
    content.append(prose);
  } else if (pageKey === "contactenos") {
    renderContact(page.contact, content, page.paragraphs?.[0]);
  } else if (page.paragraphs?.length) {
    const lead = element("section", "page-lead");
    const copy = element("div", "page-lead-copy");
    copy.append(element("p", "eyebrow", "British English Institute"));
    if (pageKey === "cursos") {
      copy.append(element("h2", "course-story-title", "Un recorrido acompaÃ±ado"));
    }
    for (const paragraph of page.paragraphs || []) {
      copy.append(element("p", "", paragraph));
    }
    if (pageKey === "cursos") lead.classList.add("course-story-callout");
    if (!["cursos", "recursos", "metodologia"].includes(pageKey)) {
      const facts = element("aside", "page-lead-facts");
      facts.append(
        element("p", "eyebrow", "En BEI"),
        element("h2", "", "AprendÃ© con acompaÃ±amiento")
      );
      const factGrid = element("div", "page-fact-grid");
      for (const [symbol, label] of pagePresentations[pageKey].highlights) {
        const fact = element("div", "page-fact");
        fact.append(element("span", "", symbol), element("strong", "", label));
        factGrid.append(fact);
      }
      facts.append(factGrid);
      lead.append(copy, facts);
    } else {
      lead.classList.add("page-lead-single");
      lead.append(copy);
    }
    content.append(lead);
  }

  if (page.schedule) {
    const sectionHeading = element("div", "content-section-heading");
    sectionHeading.append(
      element("p", "eyebrow", "EncontrÃ¡ tu momento"),
      element("h2", "", "EncontrÃ¡ el horario que mejor te queda"),
      element("p", "", "ExplorÃ¡ las opciones y revisÃ¡ los turnos por nivel.")
    );
    content.append(sectionHeading);

    const wrapper = element("div", "schedule-wrap");
    const table = element("table", "schedule-table");
    const caption = element("caption");
    caption.className = "skip-link";
    caption.textContent = `Horarios de nuestros cursos: ${page.title}`;
    table.append(caption);

    const head = element("thead");
    const headerRow = element("tr");
    headerRow.append(element("th", "", "Curso"), element("th", "", "DÃ­as y horarios"));
    head.append(headerRow);
    table.append(head);

    const body = element("tbody");
    for (const row of page.schedule) {
      const tr = element("tr");
      tr.append(element("th", "", row.course), element("td", "", row.times));
      body.append(tr);
    }
    table.append(body);
    wrapper.append(table);
    content.append(wrapper);
  }

  if (pageKey === "cursos" && page.groups?.length) {
    renderCourseExplorer(content, page);
  } else if (page.groups?.length) {
    const sectionHeading = element("div", "content-section-heading");
    const [title, description] = sectionHeadings[pageKey] || [page.label, ""];
    sectionHeading.append(
      element("p", "eyebrow", page.label),
      element("h2", "", title),
      element("p", "", description)
    );
    content.append(sectionHeading);

    const grid = element("div", "content-grid");
    for (const group of page.groups) {
      const card = element("article", "info-card");
      card.append(element("h2", "", group.title));
      if (group.text) card.append(element("p", "", group.text));
      if (group.items?.length) {
        const list = element("ul");
        for (const item of group.items) list.append(element("li", "", item));
        card.append(list);
      }
      grid.append(card);
    }
    content.append(grid);
  }

  if (page.note) content.append(element("p", "note", page.note));

  if (pageKey === "quienes-somos") {
    renderSpacesCarousel(content, page.spaces);
  }

  if (pageKey === "metodologia") renderMethodology(content, page.methodology);
}

function applyDatabaseContent(content, database) {
  if (database.schedules?.length) {
    content.horarios.schedule = database.schedules.map((schedule) => ({
      course: ({
        "5th adolescents": "5th Adolescents / Adults",
        "6th adolescents": "6th Adolescents / Adults"
      })[schedule.course_name.trim().toLowerCase()] || schedule.course_name,
      times: schedule.days_and_times,
    }));
  }

  if (database.learningResources?.length) {
    const resourceGroup = content.recursos.groups.find(
      (group) => group.title === "Materiales que usamos en clase"
    );
    if (resourceGroup) resourceGroup.items = database.learningResources.map((resource) => resource.name);
  }
}

async function fetchPageContent() {
  const contentResponse = await fetch("data/content.json", { cache: "no-cache" });
  if (!contentResponse.ok) throw new Error(`No se pudo cargar el contenido (${contentResponse.status}).`);
  const content = await contentResponse.json();
  if (isLocalPreview()) return content;

  const apiUrl = new URL("../backend/api/contenido.php", document.baseURI);
  const response = await fetch(apiUrl);
  const contentType = response.headers.get("content-type") || "";
  if (!response.ok || !contentType.includes("application/json")) {
    throw new Error(`No se pudo cargar el contenido desde MySQL (${response.status}).`);
  }
  const database = await response.json();
  if (database.error) throw new Error(database.error);
  applyDatabaseContent(content, database);
  return content;
}

async function fetchMedia(section) {
  if (isLocalPreview()) {
    const manifestUrl = new URL("media-index.json", document.baseURI);
    const response = await fetch(manifestUrl);
    if (!response.ok) throw new Error(`No se pudo cargar el Ã­ndice local (${response.status}).`);
    return { data: await response.json(), baseUrl: manifestUrl };
  }

  const apiUrl = new URL(`../backend/api/listar_media.php?section=${encodeURIComponent(section)}`, document.baseURI);
  const response = await fetch(apiUrl);
  const contentType = response.headers.get("content-type") || "";
  if (!response.ok || !contentType.includes("application/json")) {
    throw new Error(`La API de medios no estÃ¡ disponible (${response.status}).`);
  }
  const data = await response.json();
  if (data.error) throw new Error(data.error);
  return { data, baseUrl: apiUrl };
}

function createMediaCard(item, kind, openLightbox) {
  const card = element("button", "media-card");
  card.type = "button";
  card.dataset.mediaType = kind;
  card.setAttribute("aria-label", kind === "image" ? "Abrir foto de BEI" : "Abrir video de BEI");

  const source = item.url;
  if (kind === "image") {
    const image = element("img");
    image.src = source;
    image.alt = "FotografÃ­a de British English Institute";
    image.loading = "lazy";
    image.decoding = "async";
    image.addEventListener("error", () => card.remove(), { once: true });
    card.append(image);
  } else {
    const video = element("video");
    video.src = source;
    video.muted = true;
    video.playsInline = true;
    video.preload = "metadata";
    video.addEventListener("error", () => card.remove(), { once: true });
    card.append(video);
  }
  card.addEventListener("click", () => openLightbox({ ...item, url: source, kind }));
  return card;
}

function placeGalleryInPage(gallery) {
  const content = document.getElementById("page-content");
  const pageContent = content.closest(".page-content");
  if (pageKey === "metodologia") {
    if (pageContent) pageContent.after(gallery);
    return;
  }
  const anchor = content.querySelector(".home-intro, .page-lead, .content-section-heading")
    || content.firstElementChild;
  if (!pageContent || !anchor || pageContent.dataset.galleryPlaced === "true") return;

  const continuation = element("section", "page-content page-content-continuation");
  const continuationContent = element("div", "content-wrap");
  while (anchor.nextElementSibling) {
    continuationContent.append(anchor.nextElementSibling);
  }
  if (continuationContent.childElementCount > 0) {
    continuation.append(continuationContent);
  }

  pageContent.classList.add("page-content-split");
  pageContent.dataset.galleryPlaced = "true";
  pageContent.after(gallery);
  if (continuationContent.childElementCount > 0) gallery.after(continuation);
}

async function renderGallery(section, mediaResult) {
  const gallery = document.getElementById("gallery-section");
  const grid = document.getElementById("media-grid");
  const status = document.getElementById("gallery-status");
  const filters = [...document.querySelectorAll(".gallery-filter")];
  const title = document.getElementById("gallery-title");
  const description = gallery.querySelector(".section-heading > p");
  const items = [];
  placeGalleryInPage(gallery);
  const layouts = {
    "quienes-somos": ["ken-burns"],
    cursos: ["masonry-hover", "Aprendemos en cada etapa", "DeslizÃ¡ para conocer nuestros cursos y actividades."],
    recursos: ["staggered", "Ideas para aprender", "ConocÃ© los materiales que usamos para practicar inglÃ©s."],
    metodologia: ["reels-vertical", "MetodologÃ­a en imÃ¡genes", "Clases participativas, actividades y experiencias de aprendizaje de BEI."],
    eventos: ["carousel-kenburns", "Eventos y celebraciones", "Halloween y momentos especiales de BEI."],
    contactenos: ["contact", "ConectÃ¡ con BEI", "ConocÃ© nuestras aulas y actividades."],
    horarios: ["schedule", "La semana en BEI", "En esta secciÃ³n compartimos fotos de nuestras clases y actividades."]
  };
  const [layout, heading, summary] = layouts[section] || ["bento", "Un vistazo a BEI", "Compartimos nuestras clases, actividades y espacios."];
  gallery.dataset.layout = layout;
  title.textContent = heading;
  description.textContent = summary;
  let activeFilter = "all";

  try {
    if (mediaResult?.error) throw mediaResult.error;
    const { data, baseUrl } = mediaResult || await fetchMedia(section);
    const images = data.images?.[section] || data.images || [];
    const videos = Array.isArray(data.videos)
      ? data.videos
      : data.videos?.[section] || [];
    const seenImages = new Set();
    for (const image of images) {
      const url = new URL(image.src, baseUrl).href;
      const version = new URL(url).searchParams.get("v");
      const identity = version ? `v:${version}` : `${image.name}:${url}`;
      if (seenImages.has(identity)) continue;
      seenImages.add(identity);
      items.push({ ...image, kind: "image", url });
    }
    const featuredCourseVideos = section === "cursos"
      ? videos.map((video) => ({ ...video, kind: "video", url: new URL(video.src, baseUrl).href }))
      : [];
    if (featuredCourseVideos.length > 0) {
      featuredCourseVideos.sort((first, second) => {
        const order = (item) => /kids|niÃ±|ninos/i.test(item.name) ? 0 : /adult/i.test(item.name) ? 2 : 1;
        return order(first) - order(second);
      });
      const featured = element("section", "course-video-featured");
      featured.setAttribute("aria-labelledby", "course-video-title");
      const featuredContent = element("div", "content-wrap");
      const featuredHeading = element("div", "section-heading");
      const titleGroup = element("div");
      titleGroup.append(
        element("p", "eyebrow", "ConocÃ© nuestras propuestas"),
        element("h2", "", "Cursos en acciÃ³n")
      );
      titleGroup.querySelector("h2").id = "course-video-title";
      featuredHeading.append(titleGroup, element("p", "", "Kids, Adolescents y Adults: descubrÃ­ nuestras clases en acciÃ³n."));
      const videoGrid = element("div", "course-video-grid");
      for (const [index, item] of featuredCourseVideos.entries()) {
        const isKidsCourse = /kids|niÃ±|ninos/i.test(item.name);
        const courseTitle = isKidsCourse ? "Kids" : /adult/i.test(item.name) ? "Adults" : `Cursos ${index + 1}`;
        const videoCard = element("article", "course-video-card");
        const videoTitle = element("h3", "", courseTitle);
        const video = element("video");
        video.src = item.url;
        video.controls = true;
        video.playsInline = true;
        video.preload = "metadata";
        video.setAttribute("aria-label", courseTitle);
        video.addEventListener("error", () => {
          videoCard.classList.add("is-unavailable");
          videoTitle.textContent = `${courseTitle} (video no disponible)`;
        }, { once: true });
        videoCard.append(videoTitle, video);
        videoGrid.append(videoCard);
        if (isKidsCourse) {
          const adolescentsCard = element("article", "course-video-card course-promo-card");
          adolescentsCard.append(element("h3", "", "Adolescents"));
          const image = element("img");
          image.src = new URL("assets/img/img_cursos/cursos-adolescents-cambridge.jpg", document.baseURI).href;
          image.alt = "Curso Adolescents: preparaciÃ³n para el examen Cambridge B2 First";
          image.loading = "lazy";
          image.decoding = "async";
          adolescentsCard.append(image);
          videoGrid.append(adolescentsCard);
        }
      }
      featuredContent.append(featuredHeading, videoGrid);
      featured.append(featuredContent);
      gallery.before(featured);
    }
    if (section !== "cursos") {
      for (const video of videos) {
        items.push({ ...video, kind: "video", url: new URL(video.src, baseUrl).href });
      }
    }

    if (items.length === 0) {
      gallery.hidden = true;
      status.textContent = "";
      return;
    }

    gallery.hidden = false;
    gallery.classList.remove("social-only");
    for (const filter of filters) filter.hidden = false;
    grid.hidden = false;
    const galleryItems = items.length === 1 ? "1 elemento" : `${items.length} elementos`;
    description.textContent = section === "cursos" && featuredCourseVideos.length > 0
      ? `${summary} Los videos destacados estÃ¡n arriba. ${galleryItems} en el carrusel.`
      : `${summary} ${galleryItems} disponibles.`;
    const mediaCounts = {
      image: items.filter((item) => item.kind === "image").length,
      video: items.filter((item) => item.kind === "video").length,
    };
    const dialog = document.getElementById("lightbox");
    const stage = document.getElementById("lightbox-stage");
    let activeIndex = 0;
    const visibleItems = () => items.filter((item) => activeFilter === "all" || item.kind === activeFilter);

    const showItem = (index) => {
      const available = visibleItems();
      activeIndex = (index + available.length) % available.length;
      const item = available[activeIndex];
      stage.replaceChildren();
      if (item.kind === "image") {
        const image = element("img", "lightbox-media");
        image.src = item.url;
        image.alt = "FotografÃ­a de British English Institute";
        stage.append(image);
      } else {
        const video = element("video", "lightbox-media");
        video.src = item.url;
        video.controls = true;
        video.autoplay = true;
        video.playsInline = true;
        stage.append(video);
      }
    };

    const openLightbox = (item) => {
      const index = visibleItems().findIndex((candidate) => candidate.name === item.name && candidate.kind === item.kind);
      showItem(Math.max(index, 0));
      dialog.showModal();
    };

    if (layout === "carousel") {
      const controls = element("div", "gallery-carousel-controls");
      const previous = element("button", "gallery-carousel-control", "â† Anterior");
      const togglePlayback = element("button", "gallery-carousel-control gallery-carousel-toggle", "Pausar");
      const next = element("button", "gallery-carousel-control", "Siguiente â†’");
      previous.type = "button";
      togglePlayback.type = "button";
      next.type = "button";
      previous.setAttribute("aria-label", "Desplazar galerÃ­a hacia atrÃ¡s");
      next.setAttribute("aria-label", "Desplazar galerÃ­a hacia adelante");
      togglePlayback.setAttribute("aria-label", "Pausar avance automÃ¡tico");
      const scrollTrack = (direction) => {
        const card = grid.querySelector(".media-card");
        if (!card) return;
        const gap = Number.parseFloat(getComputedStyle(grid).columnGap) || 16;
        const atEnd = grid.scrollLeft + grid.clientWidth >= grid.scrollWidth - 2;
        if (direction > 0 && atEnd) {
          grid.scrollTo({
            left: 0,
            behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
          });
          return;
        }
        grid.scrollBy({
          left: direction * (card.getBoundingClientRect().width + gap),
          behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
        });
      };
      let playbackPaused = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      let interactionPaused = false;
      const updatePlaybackButton = () => {
        togglePlayback.textContent = playbackPaused ? "Reanudar" : "Pausar";
        togglePlayback.setAttribute(
          "aria-label",
          playbackPaused ? "Reanudar avance automÃ¡tico" : "Pausar avance automÃ¡tico"
        );
      };
      window.setInterval(() => {
        const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        if (!playbackPaused && !interactionPaused && !document.hidden && !prefersReducedMotion) {
          scrollTrack(1);
        }
      }, 5000);
      previous.addEventListener("click", () => scrollTrack(-1));
      next.addEventListener("click", () => scrollTrack(1));
      togglePlayback.addEventListener("click", () => {
        playbackPaused = !playbackPaused;
        updatePlaybackButton();
      });
      grid.addEventListener("pointerenter", () => { interactionPaused = true; });
      grid.addEventListener("pointerleave", () => { interactionPaused = false; });
      grid.addEventListener("focusin", () => { interactionPaused = true; });
      grid.addEventListener("focusout", (event) => {
        if (!grid.contains(event.relatedTarget)) interactionPaused = false;
      });
      controls.append(previous, togglePlayback, next);
      gallery.querySelector(".gallery-filters").after(controls);
      updatePlaybackButton();
      gallery.dataset.carouselInterval = "5000";
    }

    if (layout === "carousel-kenburns") {
      const wrap = element("div", "carousel-kenburns-wrap");
      wrap.style.position = "relative";
      wrap.style.overflow = "hidden";
      wrap.style.borderRadius = "24px";
      const track = element("div", "carousel-kenburns-track");
      track.style.display = "flex";
      track.style.transition = "transform 0.8s cubic-bezier(0.23, 1, 0.32, 1)";
      track.style.width = "100%";
      const slides = [];
      for (const item of items) {
        const slide = element("div", "carousel-kenburns-slide");
        slide.style.flex = "0 0 100%";
        slide.style.maxWidth = "100%";
        const img = element("img");
        img.src = item.url;
        img.alt = item.name || "FotografÃ­a de BEI";
        img.style.width = "100%";
        img.style.height = "450px";
        img.style.objectFit = "cover";
        img.style.display = "block";
        img.dataset.kenburns = "true";
        slide.appendChild(img);
        track.appendChild(slide);
        slides.push(slide);
      }
      let cur = 0;
      function applyKB(el) {
        const im = el.querySelector("img");
        if (!im) return;
        const sc = 1 + Math.random() * 0.15;
        const tx = (Math.random() - 0.5) * 40;
        const ty = (Math.random() - 0.5) * 40;
        im.style.transition = "transform 12s cubic-bezier(0.25,0.46,0.45,0.94)";
        im.style.transform = `scale(${sc}) translate(${tx}px,${ty}px)`;
      }
      function upd() {
        track.style.transform = `translateX(-${cur * 100}%)`;
        slides.forEach((s, i) => {
          s.style.opacity = i === cur ? "1" : "0";
          if (i === cur) applyKB(s);
        });
      }
      const pb = element("button", "carousel-kenburns-prev");
      pb.innerHTML = "â€¹"; pb.type = "button";
      pb.style.cssText = "position:absolute;top:50%;left:1rem;transform:translateY(-50%);z-index:10;background:rgba(0,0,0,0.4);color:#fff;border:none;width:48px;height:48px;border-radius:50%;font-size:2rem;cursor:pointer";
      const nb = element("button", "carousel-kenburns-next");
      nb.innerHTML = "â€º"; nb.type = "button";
      nb.style.cssText = "position:absolute;top:50%;right:1rem;transform:translateY(-50%);z-index:10;background:rgba(0,0,0,0.4);color:#fff;border:none;width:48px;height:48px;border-radius:50%;font-size:2rem;cursor:pointer";
      pb.onclick = () => { cur = (cur - 1 + slides.length) % slides.length; upd(); };
      nb.onclick = () => { cur = (cur + 1) % slides.length; upd(); };
      let ai = setInterval(() => { cur = (cur + 1) % slides.length; upd(); }, 5000);
      wrap.addEventListener("mouseenter", () => clearInterval(ai));
      wrap.addEventListener("mouseleave", () => { ai = setInterval(() => { cur = (cur + 1) % slides.length; upd(); }, 5000); });
      wrap.appendChild(track);
      wrap.appendChild(pb);
      wrap.appendChild(nb);
      const dots = element("div", "carousel-kenburns-dots");
      dots.style.cssText = "position:absolute;bottom:1rem;left:50%;transform:translateX(-50%);display:flex;gap:0.5rem;z-index:10";
      const dotEls = [];
      for (let i = 0; i < slides.length; i++) {
        const d = element("button", i === 0 ? "carousel-dot active" : "carousel-dot");
        d.type = "button";
        d.style.cssText = "width:10px;height:10px;border-radius:50%;border:none;background:" + (i === 0 ? "#113047" : "rgba(255,255,255,0.5)") + ";cursor:pointer";
        d.onclick = () => { cur = i; upd(); };
        dots.appendChild(d);
        dotEls.push(d);
      }
      const origUpd = upd;
      upd = () => { origUpd(); dotEls.forEach((d, i) => { d.style.background = i === cur ? "#113047" : "rgba(255,255,255,0.5)"; d.className = i === cur ? "carousel-dot active" : "carousel-dot"; }); };
      wrap.appendChild(dots);
      gallery.parentNode.insertBefore(wrap, gallery);
      gallery.hidden = true; grid.hidden = true;
      for (const f of filters) f.hidden = true;
      upd();
    }

    if (layout === "reels-vertical") {
      const wrap = element("div", "reels-vertical-wrap");
      wrap.style.cssText = "position:relative;width:100%;max-width:500px;margin:0 auto;height:700px;overflow:hidden;border-radius:24px;background:#000";
      const track = element("div", "reels-vertical-track");
      track.style.cssText = "display:flex;flex-direction:column;transition:transform 0.6s cubic-bezier(0.23,1,0.32,1);height:100%";
      let ri = 0;
      const rslides = [];
      for (const item of items) {
        const slide = element("div", "reels-slide");
        slide.style.cssText = "flex:0 0 100%;height:100%;position:relative;overflow:hidden";
        const im = element("img");
        im.src = item.url;
        im.alt = item.name || "FotografÃ­a de BEI";
        im.style.cssText = "width:100%;height:100%;object-fit:cover;display:block";
        const prog = element("div", "reels-progress");
        prog.style.cssText = "position:absolute;top:0;left:0;height:4px;background:rgba(255,255,255,0.3);width:0%;z-index:5";
        const pfill = element("div", "reels-progress-fill");
        pfill.style.cssText = "position:absolute;top:0;left:0;height:100%;background:#113047;width:0%;transition:none";
        prog.appendChild(pfill);
        const ov = element("div", "reels-overlay");
        ov.style.cssText = "position:absolute;top:0;left:0;width:100%;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:1rem;box-sizing:border-box;z-index:8;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,0.6))";
        const tt = element("div", "reels-title");
        tt.textContent = item.name || "BEI";
        tt.style.cssText = "font-size:1.25rem;font-weight:700;text-shadow:0 1px 3px rgba(0,0,0,0.8)";
        const ctrls = element("div", "reels-controls");
        ctrls.style.cssText = "display:flex;justify-content:center;gap:1rem";
        const pu = element("button", "reels-pause");
        pu.innerHTML = "âšâš"; pu.type = "button";
        pu.style.cssText = "background:rgba(255,255,255,0.2);color:#fff;border:none;width:44px;height:44px;border-radius:50%;cursor:pointer;font-size:1.25rem";
        const nx = element("button", "reels-next");
        nx.innerHTML = "â€º"; nx.type = "button";
        nx.style.cssText = "background:rgba(255,255,255,0.2);color:#fff;border:none;width:44px;height:44px;border-radius:50%;cursor:pointer;font-size:1.25rem";
        ctrls.appendChild(pu); ctrls.appendChild(nx);
        ov.appendChild(tt); ov.appendChild(ctrls);
        slide.appendChild(im); slide.appendChild(prog); slide.appendChild(ov);
        track.appendChild(slide);
        rslides.push({ slide: slide, pfill: pfill });
      }
      function updR() {
        track.style.transform = `translateY(-${ri * 100}%)`;
        rslides.forEach((s, i) => { s.pfill.style.width = i === ri ? "100%" : "0%"; s.pfill.style.transition = i === ri ? "width 6s linear" : "none"; });
      }
      let paused = false;
      let riInt;
      function startR() { if (paused) return; clearInterval(riInt); riInt = setInterval(() => { ri = (ri + 1) % rslides.length; updR(); }, 6000); }
      pu.onclick = () => { paused = !paused; pu.innerHTML = paused ? "â–¶" : "âšâš"; if (paused) clearInterval(riInt); else startR(); };
      nx.onclick = () => { ri = (ri + 1) % rslides.length; updR(); if (!paused) { clearInterval(riInt); startR(); } };
      let sy = 0;
      wrap.addEventListener("touchstart", (e) => { sy = e.touches[0].clientY; });
      wrap.addEventListener("touchend", (e) => {
        const ey = e.changedTouches[0].clientY;
        const d = sy - ey;
        if (Math.abs(d) > 50) {
          ri = d > 0 ? (ri + 1) % rslides.length : (ri - 1 + rslides.length) % rslides.length;
          updR(); paused = true; pu.innerHTML = "â–¶"; clearInterval(riInt);
        }
      });
      wrap.appendChild(track);
      gallery.parentNode.insertBefore(wrap, gallery);
      gallery.hidden = true; grid.hidden = true;
      for (const f of filters) f.hidden = true;
      updR(); startR();
    }

    for (const item of items) {
      const card = createMediaCard(item, item.kind, openLightbox);
      grid.append(card);
    }

    for (const filter of filters) {
      filter.disabled = filter.dataset.filter !== "all" && mediaCounts[filter.dataset.filter] === 0;
      filter.addEventListener("click", () => {
        activeFilter = filter.dataset.filter;
        for (const button of filters) button.setAttribute("aria-pressed", String(button === filter));
        for (const card of grid.children) {
          card.hidden = activeFilter !== "all" && card.dataset.mediaType !== activeFilter;
        }
        const visibleCount = items.filter((item) => activeFilter === "all" || item.kind === activeFilter).length;
        status.textContent = visibleCount === 0
          ? `No hay ${activeFilter === "image" ? "fotos" : "videos"} disponibles.`
          : `${visibleCount} ${activeFilter === "image" ? "fotos" : activeFilter === "video" ? "videos" : "elementos"} visibles.`;
      });
    }

    const filterGroup = gallery.querySelector(".gallery-filters");
    filterGroup.hidden = mediaCounts.image === 0 || mediaCounts.video === 0;
    for (const filter of filters) {
      filter.disabled = filter.dataset.filter !== "all" && mediaCounts[filter.dataset.filter] === 0;
    }

    dialog.querySelector(".lightbox-close").addEventListener("click", () => dialog.close());
    dialog.querySelector(".lightbox-prev").addEventListener("click", () => showItem(activeIndex - 1));
    dialog.querySelector(".lightbox-next").addEventListener("click", () => showItem(activeIndex + 1));
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close();
    });
    dialog.addEventListener("close", () => stage.replaceChildren());
    status.textContent = section === "cursos" && featuredCourseVideos.length > 0
      ? `${mediaCounts.image} fotos en el carrusel y ${featuredCourseVideos.length} videos destacados arriba.`
      : `${mediaCounts.image} fotos y ${mediaCounts.video} videos disponibles.`;
  } catch (error) {
    status.className = "gallery-status error-message";
    status.textContent = error.message;
  }
}

function setupNavigation() {
  const activeLink = document.querySelector(`[data-nav="${CSS.escape(pageKey)}"]`);
  if (activeLink) activeLink.setAttribute("aria-current", "page");

  const toggle = document.querySelector(".menu-toggle");
  const nav = document.getElementById("primary-nav");
  if (!toggle || !nav) return;

  toggle.addEventListener("click", () => {
    const isOpen = toggle.getAttribute("aria-expanded") === "true";
    toggle.setAttribute("aria-expanded", String(!isOpen));
    nav.classList.toggle("is-open", !isOpen);
  });
  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) {
      toggle.setAttribute("aria-expanded", "false");
      nav.classList.remove("is-open");
    }
  });
}

function setupBackToTop() {
  const button = document.querySelector(".back-to-top");
  if (!button) return;

  const updateVisibility = () => {
    const visible = window.scrollY > 360;
    button.classList.toggle("is-visible", visible);
    button.setAttribute("aria-hidden", String(!visible));
    button.tabIndex = visible ? 0 : -1;
  };
  window.addEventListener("scroll", updateVisibility, { passive: true });
  updateVisibility();
}

async function initialize() {
  try {
    const [contentResponse] = await Promise.all([
      fetchPageContent(),
      loadComponent("site-header", "components/header.html"),
      loadComponent("site-footer", "components/footer.html")
    ]);

    const page = contentResponse[pageKey];
    if (!page) throw new Error(`No hay contenido configurado para la secciÃ³n â€œ${pageKey}â€.`);
    document.title = `${page.label} | British English Institute`;
    let mediaResult;
    try {
      mediaResult = await fetchMedia(pageKey);
    } catch (error) {
      mediaResult = { error };
    }

    renderPageContent(page, mediaResult);
    setupNavigation();
    setupBackToTop();
    await renderGallery(pageKey, mediaResult);
  } catch (error) {
    const content = document.getElementById("page-content");
    content.replaceChildren(element("p", "error-message", error.message));
  }
}

setSeasonalCursor();
initialize();




