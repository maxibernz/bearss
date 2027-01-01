/*
 * Relais personnel BeaRSS (facultatif) — à coller dans un « Worker » Cloudflare.
 * Il va chercher un flux ou un article à la place du navigateur et autorise BeaRSS à le lire.
 * BeaRSS 0.1.0 · © 2026 maxibernz · licence MIT
 */

// ⚠️ À MODIFIER : l'adresse de VOTRE site, sans barre « / » à la fin et sans le nom du dossier.
const SITES_AUTORISES = ['https://VOTRE-PSEUDO.github.io'];

const TAILLE_MAX = 5 * 1024 * 1024; // 5 Mo

export default {
  async fetch(request) {
    const origine = request.headers.get('Origin') || '';
    if (!SITES_AUTORISES.includes(origine)) return new Response('Accès refusé', { status: 403 });

    const cors = { 'Access-Control-Allow-Origin': origine, 'Vary': 'Origin' };
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    if (request.method !== 'GET') return new Response('Méthode refusée', { status: 405, headers: cors });

    let cible;
    try { cible = new URL(new URL(request.url).searchParams.get('url')); }
    catch (_e) { return new Response('Adresse invalide', { status: 400, headers: cors }); }
    if (!['http:', 'https:'].includes(cible.protocol)) return new Response('Adresse invalide', { status: 400, headers: cors });

    try {
      const reponse = await fetch(cible, {
        headers: {
          'User-Agent': 'Mozilla/5.0 (compatible; BeaRSS/0.1.0; lecteur de flux)',
          'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml, text/html;q=0.9, */*;q=0.5'
        },
        redirect: 'follow'
      });
      if (Number(reponse.headers.get('content-length')) > TAILLE_MAX) return new Response('Trop volumineux', { status: 413, headers: cors });
      const entetes = new Headers(cors);
      entetes.set('Content-Type', reponse.headers.get('content-type') || 'text/plain');
      entetes.set('X-Content-Type-Options', 'nosniff');
      entetes.set('Content-Security-Policy', 'sandbox');
      entetes.set('Cache-Control', 'public, max-age=300');
      return new Response(reponse.body, { status: reponse.status, headers: entetes });
    } catch (_e) {
      return new Response('Site injoignable', { status: 502, headers: cors });
    }
  }
};
