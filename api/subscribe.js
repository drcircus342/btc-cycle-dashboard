// Vercel Serverless Function: /api/subscribe
// 50주선 미분·돌파 신호 이메일 알림 신청 엔드포인트
// 환경변수 SUBSCRIBE_WEBHOOK_URL (예: Google Apps Script / Formspree) 또는
// RESEND_API_KEY + RESEND_AUDIENCE_ID 가 설정되어 있으면 실제 저장·발송을 수행합니다.

export default async function handler(req, res) {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ ok: false, error: "Method not allowed" });
  }

  let body = req.body;
  if (typeof body === "string") {
    try { body = JSON.parse(body); } catch { body = {}; }
  }
  const email = String((body && body.email) || "").trim().toLowerCase();
  const signals = Array.isArray(body && body.signals) ? body.signals.slice(0, 5) : ["d2_plus", "d1_plus"];
  const lang = String((body && body.lang) || "ko").slice(0, 5);

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return res.status(400).json({ ok: false, error: "invalid_email" });
  }

  const webhook = process.env.SUBSCRIBE_WEBHOOK_URL;
  const resendKey = process.env.RESEND_API_KEY;
  const audienceId = process.env.RESEND_AUDIENCE_ID;

  try {
    if (webhook) {
      const r = await fetch(webhook, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, signals, lang, source: "bitcyclelab.com", subscribedAt: new Date().toISOString() })
      });
      if (!r.ok) throw new Error("webhook_failed_" + r.status);
      return res.status(200).json({ ok: true, mode: "webhook" });
    }

    if (resendKey && audienceId) {
      const r = await fetch(`https://api.resend.com/audiences/${audienceId}/contacts`, {
        method: "POST",
        headers: {
          Authorization: `Bearer ${resendKey}`,
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ email, unsubscribed: false })
      });
      if (!r.ok) throw new Error("resend_failed_" + r.status);
      return res.status(200).json({ ok: true, mode: "resend" });
    }

    return res.status(503).json({
      ok: false,
      reason: "not_configured",
      message: "Email delivery backend is not connected yet."
    });
  } catch (err) {
    return res.status(500).json({ ok: false, error: "server_error" });
  }
}
