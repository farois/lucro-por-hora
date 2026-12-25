# Reaplica as ligacoes de producao sobre o index.html gerado pelo construtor da pagina.
import pathlib, urllib.parse
p = pathlib.Path("index.html"); h = p.read_text()
h = h.replace('action="__FORM_ACTION__"', 'action="https://docs.google.com/forms/d/e/1FAIpQLScw4JynyVI5kROrb3Pd7ICPbqf9Yj2mxINsZtIBwf2HjFOlcQ/formResponse"')
h = h.replace('name="nome"', 'name="entry.692135819"').replace('name="whatsapp"', 'name="entry.1182355553"').replace('name="email"', 'name="entry.1502753573"')
h = h.replace("var nome=form.elements.nome, whats=form.elements.whatsapp, email=form.elements.email;",
"var nome=form.elements['entry.692135819'], whats=form.elements['entry.1182355553'], email=form.elements['entry.1502753573'];")
wa = "https://wa.me/5521999776263?text=" + urllib.parse.quote("QUERO OS 3 VAZAMENTOS")
h = h.replace('href="__WHATSAPP_LINK__"', f'href="{wa}" target="_blank" rel="noopener"')
p.write_text(h)
print("patches ok")

# Fase 0 (25/12): hero alinhado + UTM/fbclid ate o checkout — reaplicar apos rebuild do Space
# (ver commit "Fase 0: placeholders fechados, hero alinhado, UTM/fbclid no checkout")
