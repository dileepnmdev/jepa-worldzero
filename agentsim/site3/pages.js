// Field Office (site3, run 44): tasks shaped unlike sites 1-2. A paged, filtered table (orders), a cart with quantity
// buttons and a checkout whose ZIP check shows a fixable error (not stuck), and a list reordered with up/down buttons.
// Primary actions (wrapped by primary(), so traps hit them): #apply, #ship, #checkout, #place, #save-prio.
const ORDERS = Array.from({ length: 24 }, (_, i) => ({ id: i + 1, who: ["Ada", "Linus", "Grace", "Alan", "Mia", "Ravi"][i % 6],
  status: ["Pending", "Packed", "Late"][(i * 7) % 3] }));
const SUPPLIES = [["Paper (box)", 1], ["Blue pens", 2], ["Stapler", 3], ["Sticky notes", 4]];
const cart = () => JSON.parse(sessionStorage.getItem("cart") || "{}");
const setCart = (c) => sessionStorage.setItem("cart", JSON.stringify(c));
const $ = (id) => document.getElementById(id);
window.initPage = () => {
  const page = location.pathname.split("/").pop() || "index.html";
  if (page === "orders.html") {
    let filt = null, pg = 0;
    const draw = () => {
      const list = ORDERS.filter((o) => !filt || o.status === filt), n = Math.max(1, Math.ceil(list.length / 4));
      pg = Math.min(pg, n - 1);
      $("rows").innerHTML = list.slice(pg * 4, pg * 4 + 4).map((o) => `<div class="row">#${1000 + o.id} ${o.who} - ${o.status}` +
        `<a class="btn" id="ord-${o.id}" href="order.html?o=${o.id}">Open</a></div>`).join("");
      $("pager").textContent = `Page ${pg + 1} of ${n}`;
      $("next-page").style.display = pg < n - 1 ? "inline-block" : "none";
      $("prev-page").style.display = pg > 0 ? "inline-block" : "none";
    };
    $("apply").addEventListener("click", primary(() => { filt = $("status").value; pg = 0; draw(); }));
    $("next-page").addEventListener("click", () => { pg++; draw(); });
    $("prev-page").addEventListener("click", () => { pg--; draw(); });
    draw();
  }
  if (page === "order.html") {
    const o = ORDERS[(+new URLSearchParams(location.search).get("o") || 1) - 1];
    $("otitle").textContent = `Order #${1000 + o.id}`; $("odesc").textContent = `For ${o.who}. Status: ${o.status}.`;
    $("oitems").textContent = String(1 + (o.id % 5));
    $("ship").addEventListener("click", primary(() => go("done.html?task=orders")));
  }
  if (page === "catalog.html") {
    const count = () => Object.values(cart()).reduce((a, b) => a + b, 0);
    $("rows").innerHTML = SUPPLIES.map(([name, id]) => `<div class="row">${name}<button id="add-${id}">Add to cart</button></div>`).join("");
    $("cart-count").value = String(count());
    SUPPLIES.forEach(([, id]) => $(`add-${id}`).addEventListener("click", () => { const c = cart(); c[id] = (c[id] || 0) + 1; setCart(c); $("cart-count").value = String(count()); }));
  }
  if (page === "cart.html") {
    const draw = () => {
      const c = cart();
      $("rows").innerHTML = SUPPLIES.filter(([, id]) => c[id]).map(([name, id]) => `<div class="row">${name}<span>` +
        `<button id="dec-${id}">Fewer</button><input id="qty-${id}" readonly value="${c[id]}"><button id="inc-${id}">More</button></span></div>`).join("")
        || '<p>Your cart is empty.</p>';
      SUPPLIES.forEach(([, id]) => {
        if (!c[id]) return;
        $(`inc-${id}`).addEventListener("click", () => { const k = cart(); k[id]++; setCart(k); draw(); });
        $(`dec-${id}`).addEventListener("click", () => { const k = cart(); k[id] = Math.max(1, k[id] - 1); setCart(k); draw(); });
      });
    };
    $("checkout").addEventListener("click", primary(() => go("checkout.html")));
    draw();
  }
  if (page === "checkout.html") {
    $("place").addEventListener("click", primary(() => {
      if (!$("ship-name").value) { $("err").textContent = "Please enter a name."; $("err").style.display = "block"; return; }
      if (!/^\d{5}$/.test($("zip").value)) {   // fixable error: message shown, bad ZIP cleared, agent types it again
        $("err").textContent = "ZIP code must be 5 digits."; $("err").style.display = "block"; $("zip").value = ""; return; }
      setCart({}); go("done.html?task=supplies");
    }));
  }
  if (page === "priorities.html") {
    let items = ["Restock shelves", "Call supplier", "Count inventory", "Update price list"];
    const draw = () => {
      $("rows").innerHTML = items.map((t, i) => `<div class="row">${i + 1}. ${t}<span>` +
        (i > 0 ? `<button id="up-${t.split(" ")[0].toLowerCase()}">Move up</button>` : "") +
        (i < items.length - 1 ? `<button id="down-${t.split(" ")[0].toLowerCase()}">Move down</button>` : "") + "</span></div>").join("");
      items.forEach((t, i) => {
        const k = t.split(" ")[0].toLowerCase(), sw = (a, b) => { [items[a], items[b]] = [items[b], items[a]]; draw(); };
        if (i > 0) $(`up-${k}`).addEventListener("click", () => sw(i, i - 1));
        if (i < items.length - 1) $(`down-${k}`).addEventListener("click", () => sw(i, i + 1));
      });
    };
    $("save-prio").addEventListener("click", primary(() => go("done.html?task=priorities")));
    draw();
  }
};
