# Telefono in orizzontale (altezza <= 500px): layout orizzontale senza CSS zoom (su iPhone lo zoom gonfia i testi) (Pietro, 17 dic)
def mobland(s):
    if 'id="mobland"' in s: return s
    s=s.replace('const land=innerWidth>innerHeight;const z=land?(innerWidth<W?innerWidth/W:1):(innerWidth>600?innerWidth/520:1);',
                'const land=innerWidth>innerHeight;const z=land?((innerWidth<W&&innerHeight>500)?innerWidth/W:1):(innerWidth>600?innerWidth/520:1);')
    s=s.replace('</head>','<meta id="mobland">\n</head>',1)
    s=s.replace('</body>','<style id="tocdrawer">@media (orientation:portrait){nav.toc{bottom:0!important;height:auto!important;max-height:none!important}}</style>\n</body>',1)
    s=s.replace('</body>','<style id="landlow">@media (orientation:landscape) and (max-height:500px){.shell{grid-template-columns:200px minmax(0,1fr)!important}.chap{grid-template-columns:minmax(0,1fr) 230px!important;column-gap:20px!important}.toc{font-size:13px}header.top{column-gap:10px!important}header.top .brand,header.top .brand *{letter-spacing:.14em!important;font-size:15px!important}.sx{width:180px!important}header.top .home{width:auto!important;min-width:max-content!important;flex:none!important}}</style>\n</body>',1)
    s=s.replace('content="width=device-width, initial-scale=1"','content="width=device-width, initial-scale=1, viewport-fit=cover"',1)
    s=s.replace('</body>','<style id="safearea">.tl2-brk em{bottom:20px!important}.shell{padding-left:env(safe-area-inset-left,0px);padding-right:env(safe-area-inset-right,0px)}@media (orientation:landscape){header.top{padding-left:calc(25px + env(safe-area-inset-left,0px))!important;padding-right:calc(25px + env(safe-area-inset-right,0px))!important}}</style>\n</body>',1)
    return s
