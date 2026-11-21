document.addEventListener("DOMContentLoaded", () => {
  const noAllergiesCheckbox = document.getElementById("id_no_allergies");
  const allergyPanel = document.getElementById("allergyDetailsPanel");
  const allergyCheckboxes = allergyPanel ? allergyPanel.querySelectorAll('input[type="checkbox"]') : [];
  const otherAllergyInput = document.getElementById("id_other_allergy");

  function syncAllergyUI() {
    if (!noAllergiesCheckbox || !allergyPanel) return;
    const isNone = noAllergiesCheckbox.checked;
    allergyPanel.style.opacity = isNone ? "0.45" : "1";
    allergyPanel.style.pointerEvents = isNone ? "none" : "auto";

    if (isNone) {
      allergyCheckboxes.forEach((cb) => (cb.checked = false));
      if (otherAllergyInput) otherAllergyInput.value = "";
    }
  }

  if (noAllergiesCheckbox) {
    noAllergiesCheckbox.addEventListener("change", syncAllergyUI);
    allergyCheckboxes.forEach((cb) => {
      cb.addEventListener("change", () => {
        if (cb.checked) {
          noAllergiesCheckbox.checked = false;
          syncAllergyUI();
        }
      });
    });
    syncAllergyUI();
  }

  const occasionSelect = document.getElementById("id_occasion");
  const pills = document.querySelectorAll("#occasionPills .pill");

  if (occasionSelect && pills.length) {
    pills.forEach((p) => {
      p.classList.toggle("active", p.dataset.val === occasionSelect.value);
      p.addEventListener("click", () => {
        occasionSelect.value = p.dataset.val;
        pills.forEach((btn) => btn.classList.remove("active"));
        p.classList.add("active");
      });
    });
  }
});
