const encoder = new TextEncoder();
const cookieName = "__Host-rl-session";
const lifetime = 7 * 24 * 60 * 60;

async function signature(key, data) {
  const digest = await crypto.subtle.sign("HMAC", key, encoder.encode(data));
  return Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, "0")).join("");
}

function equal(a, b) {
  const first = encoder.encode(a);
  const second = encoder.encode(b);
  if (first.length !== second.length) return false;
  return crypto.subtle.timingSafeEqual(first, second);
}

function sessionCookie(value, age) {
  return `${cookieName}=${value}; Path=/; Max-Age=${age}; Secure; HttpOnly; SameSite=Lax`;
}

function privateResponse(body, status, headers = {}) {
  return new Response(body, {
    status,
    headers: { "Cache-Control": "private, no-store", "X-Content-Type-Options": "nosniff", ...headers }
  });
}

function loginPage(status = 200, message = "") {
  return privateResponse(`<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Open the RL workshop</title>
<style>
body{margin:0;background:#eaf3ef;color:#173740;font:1rem/1.55 system-ui}
main{max-width:28rem;margin:10vh auto;padding:clamp(1.25rem,6vw,3rem);background:white;border-radius:1rem}
h1{font-size:2.4rem;line-height:1.08;letter-spacing:-.04em;margin:0}
label,input,button{display:block;font:inherit}label{font-weight:650}
input{width:100%;box-sizing:border-box;padding:.7rem;margin:.45rem 0 1rem;border:1px solid #47736c;border-radius:.5rem}
button{background:#126957;border:0;color:white;border-radius:.5rem;padding:.65rem 1.1rem;font-weight:650;cursor:pointer}
:focus-visible{outline:2px solid #126957;outline-offset:3px}
</style>
<main><h1>Reinforcement learning for game economy design</h1>
<p>Enter the shared password to open the 14 interactive lessons.</p>
${message ? `<p role="alert">${message}</p>` : ""}
<form method="post" action="/login"><label for="password">Password</label>
<input id="password" name="password" type="password" required maxlength="256" autocomplete="current-password">
<button>Open the course</button></form></main></html>`, status, {
    "Content-Type": "text/html; charset=utf-8",
    "Content-Security-Policy": "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'",
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const now = Math.floor(Date.now() / 1000);
    if (!env.SITE_PASSWORD || !env.SESSION_SECRET) return privateResponse("Course setup in progress.", 503);
    const key = await crypto.subtle.importKey(
      "raw", encoder.encode(env.SESSION_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]
    );
    const passwordHash = await signature(key, `password.${env.SITE_PASSWORD}`);

    if (request.method === "POST" && ["/login", "/logout"].includes(url.pathname)) {
      if (request.headers.get("Origin") !== url.origin) return privateResponse("Forbidden", 403);
      if (url.pathname === "/logout") {
        return privateResponse(null, 303, { Location: "/", "Set-Cookie": sessionCookie("", 0) });
      }
      const limited = await env.LOGIN_LIMIT.limit({ key: request.headers.get("CF-Connecting-IP") ?? "local" });
      if (!limited.success) return loginPage(429, "Wait a minute and try again.");
      if (Number(request.headers.get("Content-Length")) > 2048) return privateResponse("Request too large", 413);
      let password;
      try { password = (await request.formData()).get("password"); }
      catch { return privateResponse("Invalid form", 400); }
      if (typeof password !== "string" || password.length > 256 ||
          !equal(passwordHash, await signature(key, `password.${password}`))) {
        return loginPage(401, "Incorrect password.");
      }
      const expires = now + lifetime;
      const tag = await signature(key, `session.${expires}.${passwordHash}`);
      return privateResponse(null, 303, { Location: "/", "Set-Cookie": sessionCookie(`${expires}.${tag}`, lifetime) });
    }

    const cookie = request.headers.get("Cookie")?.split(";").map(value => value.trim())
      .find(value => value.startsWith(`${cookieName}=`))?.slice(cookieName.length + 1);
    const match = cookie?.match(/^(\d{1,12})\.([a-f0-9]{64})$/);
    if (!match || Number(match[1]) <= now || Number(match[1]) > now + lifetime ||
        !equal(match[2], await signature(key, `session.${match[1]}.${passwordHash}`))) {
      return ["/", "/login"].includes(url.pathname) && request.method === "GET"
        ? loginPage()
        : privateResponse("Sign in to open this resource.", 401);
    }
    if (url.pathname === "/login") return privateResponse(null, 303, { Location: "/" });
    if (!["GET", "HEAD"].includes(request.method)) return privateResponse("Method not allowed", 405);
    const assetUrl = new URL(request.url);
    if (assetUrl.pathname === "/") assetUrl.pathname = "/index.html";
    const asset = await env.ASSETS.fetch(new Request(assetUrl, request));
    const headers = new Headers(asset.headers);
    headers.set("Cache-Control", "private, no-store");
    headers.set("X-Content-Type-Options", "nosniff");
    headers.set("X-Frame-Options", "DENY");
    return new Response(asset.body, { status: asset.status, headers });
  }
};
