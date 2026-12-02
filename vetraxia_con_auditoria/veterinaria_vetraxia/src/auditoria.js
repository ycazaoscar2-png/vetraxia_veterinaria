// Auditoría: envía cada evento importante al servicio de auditoría (práctica Flask + MySQL).
// Es OPCIONAL y nunca debe romper VETRAXIA: si AUDIT_URL está vacío no hace nada,
// y si el servicio está apagado solo se muestra un aviso en la consola.
// Nunca se envían claves ni el contenido de los formularios: solo quién, qué, cuándo y desde dónde.

const REGLAS = [
  { metodo: 'POST',  ruta: /^\/api\/auth\/login$/,             ok: 'LOGIN_OK',           mal: 'LOGIN_FALLIDO' },
  { metodo: 'POST',  ruta: /^\/api\/auth\/registro$/,          ok: 'REGISTRO',           mal: 'REGISTRO_RECHAZADO' },
  { metodo: 'POST',  ruta: /^\/api\/auth\/olvide$/,            ok: 'RECUPERACION_SOLICITADA' },
  { metodo: 'POST',  ruta: /^\/api\/auth\/restablecer$/,       ok: 'CLAVE_CAMBIADA',     mal: 'RECUPERACION_FALLIDA' },
  { metodo: 'POST',  ruta: /^\/api\/auth\/recuperar-usuario$/, ok: 'USUARIO_RECUPERADO', mal: 'USUARIO_NO_ENCONTRADO' },
  { metodo: 'POST',  ruta: /^\/api\/citas$/,                   ok: 'CITA_CREADA' },
  { metodo: 'PATCH', ruta: /^\/api\/citas\/\d+\/reprogramar$/, ok: 'CITA_REPROGRAMADA' },
  { metodo: 'PATCH', ruta: /^\/api\/citas\/\d+\/cancelar$/,    ok: 'CITA_CANCELADA' },
  { metodo: 'PATCH', ruta: /^\/api\/citas\/\d+\/atender$/,     ok: 'CITA_ATENDIDA' },
  { metodo: 'PATCH', ruta: /^\/api\/citas\/\d+\/noasistio$/,   ok: 'CITA_NO_ASISTIO' },
  { metodo: 'POST',  ruta: /^\/api\/contacto$/,                ok: 'CONTACTO_ENVIADO' }
];
const VERBOS = { POST: 'CREADO', PUT: 'MODIFICADO', PATCH: 'MODIFICADO', DELETE: 'ELIMINADO' };

// Decide qué acción es (o null si no se audita)
function clasificar(metodo, ruta, estado) {
  for (const r of REGLAS) {
    if (r.metodo === metodo && r.ruta.test(ruta)) {
      if (estado < 400) return r.ok;
      return estado < 500 ? r.mal || null : null;
    }
  }
  // Cambios en mascotas, servicios y horarios (todo lo que no sea consultar)
  const m = ruta.match(/^\/api\/(mascotas|servicios|horarios)(\/|$)/);
  if (m && VERBOS[metodo] && estado < 400) return m[1].toUpperCase() + '_' + VERBOS[metodo];
  return null;
}

function armarEvento(req, res, accion) {
  const ruta = req.originalUrl.split('?')[0];
  const cuerpo = res.locals.cuerpo || {};
  const usuario = req.usuario || {};
  const correo = req.body && req.body.email ? String(req.body.email).trim().toLowerCase().slice(0, 100) : null;
  let detalle = req.method + ' ' + ruta;
  if (cuerpo.ticket && cuerpo.ticket.codigo) detalle += ' · ticket ' + cuerpo.ticket.codigo;
  return {
    origen: 'VETRAXIA',
    accion,
    usuario_email: correo,
    usuario_id: usuario.id || null,
    rol: usuario.rol || cuerpo.rol || null,
    detalle: detalle.slice(0, 250),
    ip: req.ip || null
  };
}

async function enviar(evento) {
  const base = process.env.AUDIT_URL;
  if (!base) return;
  try {
    const respuesta = await fetch(base.replace(/\/$/, '') + '/api/auditoria', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-Audit-Token': process.env.AUDIT_TOKEN || '' },
      body: JSON.stringify(evento),
      signal: AbortSignal.timeout(3000)
    });
    if (!respuesta.ok) console.warn('[AUDITORIA] El servicio respondió ' + respuesta.status + ' al evento ' + evento.accion);
  } catch (error) {
    console.warn('[AUDITORIA] No se pudo enviar ' + evento.accion + ': ' + error.message);
  }
}

// Middleware: espera a que la petición termine y entonces registra el evento (sin demorar la respuesta)
function auditar(req, res, next) {
  if (!process.env.AUDIT_URL) return next();
  const responder = res.json.bind(res);
  res.json = cuerpo => { res.locals.cuerpo = cuerpo; return responder(cuerpo); };
  res.on('finish', () => {
    try {
      const accion = clasificar(req.method, req.originalUrl.split('?')[0], res.statusCode);
      if (accion) enviar(armarEvento(req, res, accion));
    } catch (error) {
      console.warn('[AUDITORIA] ' + error.message);
    }
  });
  next();
}

module.exports = { auditar, clasificar, armarEvento, enviar };
