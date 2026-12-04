const topicLinks = [...document.querySelectorAll(".qa-topics a")];
const sections = [...document.querySelectorAll(".qa-panel > section")];

function showTopic() {
  const selected = sections.find(section => "#" + section.id === location.hash) ?? sections[0];

  for (const section of sections) {
    section.hidden = section !== selected;
  }

  for (const link of topicLinks) {
    if (link.hash === "#" + selected.id) {
      link.setAttribute("aria-current", "location");
    } else {
      link.removeAttribute("aria-current");
    }
  }
}

showTopic();
window.addEventListener("hashchange", () => {
  showTopic();
  document.querySelector(".qa-panel > section:not([hidden])").scrollIntoView({block: "start"});
});
