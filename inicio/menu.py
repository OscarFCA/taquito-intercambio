#!/usr/bin/env python3
"""Genera el menú digital de El Taquito: menu/index.html (eltaquito.com.mx/menu/).

Fuente: documentos/TaquitoTaurino/fuentes/Menús.md (8-dic-2026).
Para cambiar un platillo o un precio, edita las listas de abajo y corre:  python3 menu.py
Precio None = el platillo se muestra sin precio («Pregunta a tu mesero»).
"""
import html
import os
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.abspath(__file__))
WA = '525554327820'
CSS_V = '1'


def wa(texto):
    return f'https://wa.me/{WA}?text=' + quote(texto)


# ---------------------------------------------------------------------------
# CARTA: (id, título, nota de sección, [(platillo, descripción, precio), ...])
# ---------------------------------------------------------------------------
CARTA = [
    ('entradas', 'Entradas', 'Para abrir la mesa y compartir.', [
        ('Chalupitas estilo Taquito', '4 piezas', '$110'),
        ('Chalupitas con chistorra', '4 piezas', '$115'),
        ('Clásicas quesadillitas surtidas', '4 piezas', '$145'),
        ('Queso fundido', '', '$120'),
        ('Queso fundido con luz', '', None),
        ('Fiambre de manitas de puerco', '', '$180'),
        ('Lengua a la vinagreta', '', '$255'),
        ('Entremés Ranchero', '', '$325'),
        ('Entremés Licenciado', 'Carnitas, cecina de res, longaniza, queso fundido, chicharrón seco, dos quesadillitas, guacamole y nopales (400 g). Para compartir entre dos.', '$425'),
        ('Sopecitos de tuétano', '', None),
        ('Chicharrón botana', 'Con guacamole y chapulines', None),
        ('Sopecitos nacionales', '4 piezas', None),
    ]),
    ('sopas', 'Sopas y arroces', 'La sopa de médula está en nuestra carta desde 1953.', [
        ('Sopa de fideo de la abuelita', 'La clásica', '$70'),
        ('Clásica sopa de médula', 'Pica un poco, por el chipotle', '$120'),
        ('Caldo tlalpeño', '', '$140'),
        ('Sopa madrileña', '', '$160'),
        ('Sopa de fideo Taquito', 'Aguacate, chicharrón seco, cilantro, cebolla y chile verde picado', None),
        ('Sopa de nopales con huevo', 'Receta original', None),
        ('Sopa de ajo con huevo', '', None),
        ('Sopa de tortilla', '', None),
        ('Sopa de champiñones', '', None),
        ('Consomé de carnero', '', None),
        ('Consomé de pollo', 'Con verduras y huevo cocido', None),
        ('Caldo xóchitl', '', None),
        ('Jugo de carne', 'También con camarones y queso gouda', None),
        ('Arroz montado', '', None),
        ('Pozole', '', None),
    ]),
    ('clasicos', 'Lo clásico y especialidades de la casa', 'Recetas de la familia Guillén.', [
        ('Criadillas de toro', '', '$210'),
        ('Mole poblano, receta de Doña Conchita', '250 g con un cuarto de pollo', '$240'),
        ('Machitos de carnero', '', '$260'),
        ('Barbacoa de carnero con salsa borracha', 'Marinada 24 horas', '$285'),
        ('Filete', '220 g', '$325'),
        ('Cabrito al horno', 'De un mes de nacido, marinado 24 horas', '$335'),
        ('Filete sobre tuétano', '', '$395'),
        ('Carnitas estilo Don Marcos', 'Receta original desde 1917', None),
        ('Plato Don Rafa', '', None),
        ('Pastel azteca Guillén-Mayen', '', None),
        ('Filete en su jugo', '', None),
        ('Enmoladas', '', None),
        ('Arrachera', '', None),
        ('Costillitas', '', None),
    ]),
    ('chef', 'Sugerencias del chef', 'De $145 a $395.', [
        ('Albóndigas de huauzontle', 'Rellenas de queso de cabra y plátano macho, en mole poblano, verde o los dos', None),
        ('Croquetas de chicharrón prensado', '', None),
        ('Aguachile de cecina de res', '', None),
    ]),
    ('tacos', 'Dieta T: tacos y tostadas', 'Tacos de $45 a $65 y tostadas de $60 a $120. También hay tacos veganos.', [
        ('Taco de pollo', '', '$45'),
        ('Taco de lengua', 'Con frijoles y guacamole', '$65'),
        ('Tacos borrachos', 'Salsa de pulque y pasilla, nada picante', None),
        ('Tacos temascal', 'Lengua en hoja de plátano', None),
        ('Tacos De la Tía', '', None),
        ('Tacos de carnitas', '', None),
        ('Tacos de bistec', '', None),
        ('Taquitos dorados', '', None),
        ('Tacos veganos', '', '$35 a $110'),
        ('Tostada de pata', '', None),
    ]),
    ('antojitos', 'Antojitos y tortas', None, [
        ('Antojitos mexicanos', 'Gorditas, enchiladas y quesadillas de chicharrón prensado, entre otros', '$130 a $220'),
        ('Tortas de la casa', 'Con salsa bruja de chipotle y aceite de oliva. También de pollo con mole.', '$90 a $120'),
        ('Extras para tu torta', '', '$45 a $80'),
    ]),
    ('postres', 'Postres', None, [
        ('Flan de la casa', '', '$90'),
        ('Chongos zamoranos', '', '$90 a $105'),
        ('Duraznos en almíbar', '', '$90 a $105'),
        ('Fresas con salsa de vainilla', '', '$135'),
        ('Natilla de la abuela', 'Con rompope', None),
        ('Buñuelos', 'Con mermelada de calabaza de la casa', None),
        ('Plátanos fritos', '', None),
    ]),
    ('cafes', 'Cafés y tés', None, [
        ('Café de olla', '', '$50'),
        ('Cafés y tés', 'Seis opciones', '$50 a $60'),
    ]),
    ('temporada', 'De temporada', None, [
        ('Romeritos, bacalao y ponche', 'Todo diciembre', 'Ver Navidad'),
        ('Chiles en nogada', 'Agosto y septiembre', '$430'),
        ('El especial del mes', 'Cada mes, algo nuevo de la cocina', 'Pregunta'),
    ]),
]

CHIPS = [('navidad', 'Navidad'), ('ejecutivo', 'Ejecutivo $159'), ('entradas', 'Entradas'), ('sopas', 'Sopas'),
         ('clasicos', 'Clásicos de la casa'), ('chef', 'Del chef'), ('tacos', 'Tacos'), ('antojitos', 'Antojitos y tortas'),
         ('postres', 'Postres'), ('cafes', 'Cafés'), ('temporada', 'Temporada'), ('bebidas', 'Bebidas'),
         ('promociones', 'Promociones'), ('eventos', 'Eventos'), ('1953', 'La carta de 1953')]

E = html.escape


def platillo(nombre, desc, precio):
    p = f'<span class="pr">{E(precio)}</span>' if precio else '<span class="pr consulta">Pregunta</span>'
    d = f'<span class="ds">{E(desc)}</span>' if desc else ''
    return (f'<li class="it" data-q="{E((nombre + " " + desc).lower())}"><div class="it-n"><b>{E(nombre)}</b>{d}</div>'
            f'<i class="pt" aria-hidden="true"></i>{p}</li>')


def seccion_carta(sid, titulo, nota, items):
    n = f'<p class="nota-s">{E(nota)}</p>' if nota else ''
    li = ''.join(platillo(*i) for i in items)
    return f'<section class="sec" id="{sid}"><h2>{E(titulo)}</h2>{n}<ul class="lista">{li}</ul></section>'


def tabla(filas, cab):
    th = ''.join(f'<th>{E(c)}</th>' for c in cab)
    tr = ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in f) + '</tr>' for f in filas)
    return f'<div class="tabla"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


NAVIDAD = f'''
<section class="sec navidad" id="navidad">
  <div class="eyebrow">Diciembre 2026</div>
  <h2>Menú de Navidad</h2>
  <div class="nav-grid">
    <article class="card">
      <h3>Sobre pedido</h3>
      <p class="nota-s">Pídelo con 8 días de anticipación. <b>Para la cena del 24, a más tardar el 16 de diciembre; para Año Nuevo, el 23.</b></p>
      <h4>Pavo al horno</h4>
      <p class="ds">Marinado con vino blanco y naranja. Relleno de carne molida con frutos secos y frescos, nueces y almendras.</p>
      {tabla([('Chico', '5 a 6 kg', '8 a 10 personas', '$2,550'), ('Grande', '8 a 10 kg', '15 personas', '$3,350')], ('Tamaño', 'Peso', 'Rinde', 'Precio'))}
      <h4>Pierna o lomo de cerdo</h4>
      <p class="ds">Mínimo 4 kg, para 8 a 10 personas. Elige el relleno:</p>
      <ul class="lista">
        {platillo('Taquito', 'Marinado al pibil, relleno de queso gouda. Con cebollitas encurtidas y habanero.', '$2,600')}
        {platillo('Navidad', 'Relleno de fruta seca con piñones y nueces, glaseado en salsa de tamarindo con ciruela.', '$2,850')}
        {platillo('Felices Fiestas', 'Relleno de manzana con queso crema y nuez, envuelto en tocino y bañado en salsa de chile guajillo con miel.', '$2,985')}
      </ul>
      <h4>Noche de Invierno</h4>
      <p class="ds">Panqué de vainilla con amaranto, glaseado de mandarina, frutos rojos y pistaches, con salsa de ponche de frutas con licor de almendra.</p>
      <ul class="lista">
        {platillo('Panqué completo', '', '$680')}
        {platillo('Orden', '', '$195')}
      </ul>
      <a class="btn btn-rojo" data-ev="whatsapp_click" data-src="menu_navidad_pedido" target="_blank" rel="noopener"
         href="{E(wa('Hola, vengo del menú digital. Quiero hacer un pedido de Navidad: __ para el día __.'))}">Haz tu pedido por WhatsApp</a>
    </article>
    <article class="card">
      <h3>En el restaurante, todo diciembre</h3>
      <ul class="lista">
        {platillo('Romeritos con tortitas de camarón', '300 g aprox.', '$290')}
        {platillo('Bacalao a la vizcaína', '300 g aprox.', '$345')}
        {platillo('Romeritos', 'El kilo, para llevar', '$730')}
        {platillo('Bacalao a la vizcaína', 'El kilo, para llevar', '$985')}
        {platillo('Ponche de frutas', 'El litro', '$75')}
      </ul>
      <p class="nota-s">Los kilos de romeritos y bacalao también se llevan a casa para la cena del 24.</p>
      <a class="btn btn-verde" data-ev="whatsapp_click" data-src="menu_navidad_kilos" target="_blank" rel="noopener"
         href="{E(wa('Hola, vengo del menú digital. Quiero apartar romeritos o bacalao por kilo para el día __.'))}">Aparta tus kilos</a>
    </article>
  </div>
</section>'''

EJECUTIVO = f'''
<section class="sec" id="ejecutivo">
  <div class="ejec">
    <div class="ejec-precio"><span>Menú ejecutivo</span><b>$159</b><small>Lunes a jueves · 1 a 4 pm</small></div>
    <div>
      <ul class="incluye"><li>Sopa</li><li>Arroz o pasta</li><li>Plato fuerte</li><li>Postre sencillo</li><li>Agua del día</li></ul>
      <p class="nota-s">Los postres elaborados, refrescos, cerveza y cocteles se cobran aparte. No aplica en viernes. De 3 a 4 pm convive con el 2×1 en coctelería y el 3×2 en cerveza.</p>
      <a class="btn btn-rojo" data-ev="whatsapp_click" data-src="menu_ejecutivo" target="_blank" rel="noopener"
         href="{E(wa('Hola, vengo del menú digital. ¿Qué incluye hoy el menú ejecutivo?'))}">Pregunta el menú de hoy</a>
    </div>
  </div>
</section>'''

BEBIDAS = f'''
<section class="sec" id="bebidas">
  <h2>Bebidas</h2>
  <h3>Cervezas · $63</h3>
  <p class="ds">Corona, Victoria, Modelo Especial, Negra Modelo, Indio, XX Lager, Ámbar, Pacífico y Heineken. También Heineken sin alcohol.</p>
  <ul class="lista">
    {platillo('Michelada', 'Cargo extra sobre tu cerveza', '+$15')}
    {platillo('Cubana', 'Cargo extra sobre tu cerveza', '+$20')}
    {platillo('Clamato', 'Cargo extra sobre tu cerveza', '+$30')}
  </ul>
  <h3>Destilados</h3>
  <ul class="lista">
    {platillo('Por copa', '2 onzas', '$80 a $250')}
    {platillo('Por botella', 'Incluye 6 refrescos chicos o 1 litro de jugo', '$950 a $8,200')}
  </ul>
  {tabla([('Tequila', 'Jimador, Sauza Hornitos, Siete Leguas Blanco', 'Don Julio 70, Dobel Diamante, 1800 Cristalino'),
          ('Ron', 'Bacardí Blanco, Añejo y Solera, Appleton Blanco, Flor de Caña Blanco y Cuatro Años, Matusalem Clásico', 'Appleton Estate, Abuelo'),
          ('Brandy', 'Don Pedro, Presidente, Terry', 'Torres 20, Cardenal Mendoza, Duque de Alba')],
         ('', 'De la casa · copa de $115 a $125', 'Premium'))}
  <p class="nota-s">También hay mezcal, vodka, gin, whisky, coñac, cremas y licores.</p>
  <h3>De la barra</h3>
  <p class="ds">Carajillo con Licor 43, mezcalitas de frutos rojos y maracuyá, palomas, cubas, limonadas y bebidas frutales. Cada coctel lleva 1½ onzas de licor. Pregunta a tu mesero por los vinos de la casa.</p>
</section>'''

PROMOS = '''
<section class="sec" id="promociones">
  <h2>Promociones</h2>
  <div class="promos">
    <article class="pm estrella"><b>2×1 en cerveza</b><span>Lunes a jueves · 6 a 6:30 pm</span><small>La salida de la oficina sabe mejor aquí</small></article>
    <article class="pm"><b>2×1 en coctelería</b><span>Lunes a jueves · 3 a 7 pm</span><small>Tequila, ron o brandy</small></article>
    <article class="pm"><b>3×2 en cerveza</b><span>Lunes a jueves · 3 a 6 pm y 6:30 a 7 pm</span><small>Tres cervezas iguales por $126</small></article>
    <article class="pm"><b>Menú ejecutivo $159</b><span>Lunes a jueves · 1 a 4 pm</span><small>Sopa, arroz o pasta, plato fuerte, postre y agua</small></article>
    <article class="pm"><b>Viernes de botella</b><span>Viernes · todo el día</span><small>Entremés Licenciado de cortesía con cada botella. Hay música en vivo y karaoke.</small></article>
    <article class="pm"><b>Tu postal de Intercambio con Sabor</b><span>Lunes a viernes</span><small>Créala y llévate 2×1 en bebidas o 10% en tu consumo · <a href="https://eltaquito.com.mx/postal/#crea" data-ev="cta_click" data-src="menu_postal">crear mi postal</a></small></article>
  </div>
  <p class="nota-s">Sábado y domingo no hay promociones. Promociones no acumulables. Una promoción por cliente. Válidas en los días y horarios indicados, hasta agotar existencias.</p>
</section>'''

EVENTOS = f'''
<section class="sec" id="eventos">
  <h2>Eventos y fin de año</h2>
  <p class="ds">En nuestra planta alta, para unas 70 personas, o en tu casa u oficina.</p>
  <ul class="incluye"><li>Taquizas</li><li>Parrilladas</li><li>Bufé</li><li>Menús formales</li><li>Platillos de temporada</li><li>Barra libre</li><li>Música en vivo</li><li>Karaoke</li></ul>
  <a class="btn btn-verde" data-ev="whatsapp_click" data-src="menu_eventos" target="_blank" rel="noopener"
     href="{E(wa('Hola, vengo del menú digital. Quiero cotizar un evento para __ personas el día __.'))}">Cotiza tu evento</a>
</section>'''

HISTORICA = f'''
<section class="sec h1953" id="1953">
  <div class="eyebrow">Del archivo de la familia</div>
  <h2>La carta de 1953</h2>
  <p class="ds">En Carmen 69, cuando El Taquito se anunciaba como «el único restaurante taurino de México». Estos platillos siguen en la carta.</p>
  {tabla([('Sopa de médula', '$2.50', '$120'), ('Sopa madrileña', '$2.50', '$160'), ('Caldo tlalpeño', '$5.00', '$140'),
          ('Barbacoa con salsa borracha', '$6.00', '$285'), ('Cabrito al horno', '$6.00', '$335'), ('Machitos de carnero', '$6.00', '$260'),
          ('Criadillas de toro', '$6.00', '$210'), ('Lengua a la vinagreta', '$5.00', '$255'), ('Fiambre de manitas de puerco', '$6.00', '$180'),
          ('Chalupas poblanas (4)', '$2.50', '$110'), ('Chongos, flan o duraznos', '$1.25', '$90 a $105'), ('Café de olla', '$0.50', '$50'),
          ('Taco de lengua', '$0.75', '$65'), ('Tequila o mezcal', '$1.00', 'Desde $80')], ('Platillo', '1953', 'Hoy'))}
  <p class="nota-s">Entonces también había mole de guajolote, menudo, tacos de gusano, de criadillas y de sesos, tepache y cocteles como las Banderillas de Fuego y el Golden Fizz.</p>
</section>'''

RESERVA = wa('Hola, vengo del menú digital. Quiero reservar mesa para __ personas el día __ a las __.')

pagina = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Menú · El Taquito, cocina mexicana desde 1917</title>
<meta name="description" content="La carta de El Taquito: mole de Doña Conchita, sopa de médula, cabrito, barbacoa con salsa borracha, menú ejecutivo de $159, menú de Navidad, bebidas y promociones. Miguel Noreña 25, San José Insurgentes.">
<link rel="canonical" href="https://eltaquito.com.mx/menu/">
<meta property="og:type" content="website">
<meta property="og:title" content="Menú de El Taquito · desde 1917">
<meta property="og:description" content="Carta, menú de Navidad, bebidas y promociones.">
<meta property="og:image" content="https://eltaquito.com.mx/assets/og-inicio.jpg">
<meta property="og:url" content="https://eltaquito.com.mx/menu/">
<link rel="icon" href="../favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="../icon-32.png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lobster&family=Lora:ital,wght@0,400;0,600;1,400;1,600&family=Montserrat:wght@400;500;600;700;800&family=Oswald:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../home.css?v=9">
<link rel="stylesheet" href="menu.css?v={CSS_V}">
<!-- MEDICIÓN: pega aquí GA4 / píxel de Meta (mismos eventos que el inicio) -->
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Restaurant","name":"El Taquito","url":"https://eltaquito.com.mx/","hasMenu":"https://eltaquito.com.mx/menu/","servesCuisine":"Cocina mexicana tradicional","telephone":"+52 55 5526 7699",
"address":{{"@type":"PostalAddress","streetAddress":"Calle Miguel Noreña 25","addressLocality":"San José Insurgentes, Benito Juárez","addressRegion":"Ciudad de México","postalCode":"03900","addressCountry":"MX"}}}}
</script>
</head>
<body>
<header class="top">
  <div class="wrap top-in">
    <a href="../" class="logo"><img src="../assets/logo-crema.png" alt="El Taquito, desde 1917" width="160" height="55"></a>
    <nav class="menu" aria-label="Secciones">
      <a href="../">Inicio</a><a href="#navidad">Navidad</a><a href="#entradas">Carta</a><a href="#bebidas">Bebidas</a><a href="#promociones">Promociones</a>
    </nav>
    <a class="btn btn-rojo btn-sm" data-ev="whatsapp_click" data-src="menu_header" href="{E(RESERVA)}" target="_blank" rel="noopener">Reservar</a>
  </div>
</header>
<main>
<section class="m-hero">
  <div class="wrap">
    <div class="eyebrow">Menú digital</div>
    <h1>Nuestra carta <span class="acento">desde 1917</span></h1>
    <p class="lead-m">Miguel Noreña 25, San José Insurgentes · lunes a sábado de 1 a 10 pm, domingo de 1 a 8 pm.</p>
    <label class="buscar"><span class="sr">Buscar en el menú</span><input type="search" id="buscar" placeholder="Busca un platillo: mole, médula, cabrito…" autocomplete="off"></label>
  </div>
</section>
<nav class="chips-m" id="chips" aria-label="Secciones del menú"><div class="wrap chips-in">
  {''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in CHIPS)}
</div></nav>
<div class="wrap carta" id="carta">
  <p class="sin" id="sin" hidden>No encontramos ese platillo. Pregúntanos por WhatsApp.</p>
  {NAVIDAD}
  {EJECUTIVO}
  <p class="aviso-precios">Precios en pesos mexicanos. En los platillos que dicen «Pregunta», tu mesero te da el precio.</p>
  {''.join(seccion_carta(*c) for c in CARTA)}
  {BEBIDAS}
  {PROMOS}
  {EVENTOS}
  {HISTORICA}
</div>
</main>
<footer class="pie">
  <div class="wrap pie-in">
    <img src="../assets/logo-crema.png" alt="El Taquito" width="160" height="55">
    <p>Miguel Noreña 25, San José Insurgentes, CDMX · Teléfono 55 5526 7699 · WhatsApp 55 5432 7820 y 55 2106 6073</p>
    <p class="pie-links"><a href="../">Inicio</a> · <a href="https://eltaquito.com.mx/postal/">Intercambio con Sabor</a> · <a href="https://www.instagram.com/eltaquitotaurino/" target="_blank" rel="noopener">Instagram</a></p>
    <p class="copy">© 2026 El Taquito</p>
  </div>
</footer>
<a class="barra-movil" data-ev="whatsapp_click" data-src="menu_barra" href="{E(RESERVA)}" target="_blank" rel="noopener">Reserva por WhatsApp</a>
<script>
(function () {{
  document.addEventListener('click', function (e) {{
    var a = e.target.closest('[data-ev]'); if (!a) return;
    var ev = a.getAttribute('data-ev'), src = a.getAttribute('data-src') || '';
    if (typeof window.gtag === 'function') window.gtag('event', ev, {{ origen: src }});
    if (typeof window.fbq === 'function' && ev === 'whatsapp_click') window.fbq('track', 'Contact', {{ origen: src }});
  }});
  /* Buscador: oculta los platillos y secciones que no coinciden */
  var q = document.getElementById('buscar'), secs = document.querySelectorAll('.carta .sec'), sin = document.getElementById('sin');
  function norm(s) {{ return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, ''); }}
  q.addEventListener('input', function () {{
    var t = norm(q.value.trim()), alguno = false;
    document.body.classList.toggle('buscando', !!t);
    secs.forEach(function (s) {{
      var its = s.querySelectorAll('.it'), vis = 0;
      its.forEach(function (it) {{ var ok = !t || norm(it.dataset.q).indexOf(t) >= 0; it.hidden = !ok; if (ok) vis++; }});
      var ok = !t || vis > 0 || norm(s.textContent).indexOf(t) >= 0;
      s.hidden = !ok; if (ok && t) alguno = true;
    }});
    sin.hidden = !t || alguno;
  }});
  /* Chip activo según la sección visible */
  var chips = document.querySelectorAll('#chips a');
  if ('IntersectionObserver' in window) {{
    var io = new IntersectionObserver(function (es) {{
      es.forEach(function (x) {{
        if (!x.isIntersecting) return;
        chips.forEach(function (c) {{
          var on = c.getAttribute('href') === '#' + x.target.id; c.classList.toggle('on', on);
          if (on) c.parentNode.scrollTo({{ left: c.offsetLeft - 16, behavior: 'smooth' }});
        }});
      }});
    }}, {{ rootMargin: '-45% 0px -50% 0px' }});
    secs.forEach(function (s) {{ io.observe(s); }});
  }}
}})();
</script>
</body>
</html>
'''

os.makedirs(os.path.join(RAIZ, 'menu'), exist_ok=True)
open(os.path.join(RAIZ, 'menu', 'index.html'), 'w', encoding='utf-8').write(pagina)
print('menu/index.html', sum(len(c[3]) for c in CARTA), 'platillos de carta')
