/* Page layout v1.1.0: region controls for the rendered research report.
   Inlined by `build_report_html.py --regions`. No innerHTML: it only reads
   the DOM and sets `hidden` and `open`.
   Side effects: shows the Open all / Close all toolbar; opens every region
   before printing and restores the closed ones after; opens the region that
   holds a linked #target. */
(() => {
  const regions = Array.from(document.querySelectorAll("details.region"));
  const tools = document.querySelector(".region-tools");
  if (!regions.length || !tools) return;

  tools.hidden = false;
  tools.addEventListener("click", (event) => {
    const button = event.target.closest("button[data-regions]");
    if (!button) return;
    const open = button.dataset.regions === "open";
    regions.forEach((d) => { d.open = open; });
  });

  let closedBeforePrint = [];
  window.addEventListener("beforeprint", () => {
    closedBeforePrint = regions.filter((d) => !d.open);
    closedBeforePrint.forEach((d) => { d.open = true; });
  });
  window.addEventListener("afterprint", () => {
    closedBeforePrint.forEach((d) => { d.open = false; });
    closedBeforePrint = [];
  });

  const revealTarget = () => {
    if (!location.hash) return;
    const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    const region = target && target.closest("details.region");
    if (region) region.open = true;
  };
  window.addEventListener("hashchange", revealTarget);
  revealTarget();
})();
