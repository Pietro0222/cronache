"""Aggiunge l'Archivio Galattico (archivio.css / archivio.js) alla pagina costruita. Idempotente."""
import re, sys, os
p = sys.argv[1]
d = os.path.dirname(os.path.abspath(__file__))
s = open(p).read()
css = open(os.path.join(d, 'archivio.css')).read()
js = open(os.path.join(d, 'archivio.js')).read()
s = re.sub(r'<style id="archcss">.*?</style>', '', s, flags=re.S)
s = re.sub(r'/\*ARCH>\*/.*?/\*<ARCH\*/', '', s, flags=re.S)
s = s.replace('</head>', '<style id="archcss">' + css + '</style></head>', 1)
a = s.index("addEventListener('hashchange',show);show();")
b = s.index('\n}\n', a)
s = s[:b] + '\n/*ARCH>*/' + js + '/*<ARCH*/' + s[b:]
open(p, 'w').write(s)
print('archivio ok')
