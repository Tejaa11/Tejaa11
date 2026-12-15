"""Self-contained SVG animation layers for the four illustrated project ports."""
from voyage_art import image


def railway():
    # The 960-unit trip takes 10s. A 19-unit wheel makes about eight turns.
    wheels = []
    for x in (80, 118, 157):
        wheels.append(f"""
        <g transform="translate({x} 97)">
          <circle r="16" fill="#110f28" stroke="#ef9f37" stroke-width="2"/>
          <g class="drive">
            <path d="M-15 0H15M0-15V15M-11-11L11 11M-11 11L11-11"
                  stroke="#a55a38" stroke-width="3"/>
            <path d="M-14-5l3-6 5-3" fill="none" stroke="#ffe29a" stroke-width="2"/>
          </g>
          <circle r="4" fill="#ffcd62" stroke="#803222" stroke-width="2"/>
        </g>""")
    # A rigid coupling rod follows the crank pins around the three hubs.
    puffs = "".join(f'<use href="#puff" class="steam" style="animation-delay:-{i*.32:.2f}s"/>'
                    for i in range(6))
    return """
    <style>
      @keyframes cross {from{transform:translateX(0)}to{transform:translateX(-960px)}}
      @keyframes roll {to{transform:rotate(-360deg)}}
      @keyframes crank {
        0%,100%{transform:translate(0,8px)} 12.5%{transform:translate(6px,6px)}
        25%{transform:translate(8px,0)} 37.5%{transform:translate(6px,-6px)}
        50%{transform:translate(0,-8px)} 62.5%{transform:translate(-6px,-6px)}
        75%{transform:translate(-8px,0)} 87.5%{transform:translate(-6px,6px)}
      }
      @keyframes vent {
        0%{transform:translate(0,0) scale(.35);opacity:.92}
        38%{transform:translate(47px,-32px) scale(1.1);opacity:.82}
        100%{transform:translate(205px,-58px) scale(1.8);opacity:0}
      }
      .crossing{animation:cross 10s steps(600) -4.6s infinite}
      .drive{animation:roll 1.25s steps(60) infinite}
      .rod{animation:crank 1.25s linear infinite}
      .steam{opacity:0;animation:vent 1.92s steps(30) infinite}
    </style>
    <rect width="960" height="236" fill="#040e38"/>
    <g transform="translate(140 0)">""" + image("viaduct.png", 820, 273) + """</g>
    <defs>
      <linearGradient id="beam">
        <stop stop-color="#ffe697" stop-opacity="0"/>
        <stop offset="1" stop-color="#ffdf86" stop-opacity=".65"/>
      </linearGradient>
      <g id="puff">
        <path fill="#a8bde9" d="M-18-5h7v-6h14v4h9v3h7v11h-6v4H-9V8h-9Z"/>
        <path fill="#f3eeff" d="M-18-5h7v-6h14v4h9v3h5v5H5V-1h-9V4h-14Z"/>
      </g>
      <g id="engine">""" + image("express.png", 384, 128) + """</g>
      <clipPath id="coach"><rect x="211" y="12" width="173" height="108"/></clipPath>
    </defs>
    <g transform="translate(0 80)">
      <g class="crossing" transform="translate(-442 0)">
        <g id="train">
          <path d="M16 60L-113 40V98L16 70Z" fill="url(#beam)"/>
          <g transform="translate(47 10)">""" + puffs + """</g>
          <use href="#engine"/>
          <path stroke="#542439" stroke-width="5" d="M376 94h15"/>
          <g transform="translate(173 0)" clip-path="url(#coach)"><use href="#engine"/></g>
""" + "".join(wheels) + """
          <g transform="translate(80 97)">
            <g class="rod" transform="translate(0 8)">
              <path stroke="#542439" stroke-width="7" d="M0 0h77"/>
              <path stroke="#ffc55a" stroke-width="4" d="M0 0h77"/>
              <g fill="#753121" stroke="#ffdc73" stroke-width="2">
                <circle r="4"/><circle cx="38" r="4"/><circle cx="77" r="4"/>
              </g>
            </g>
          </g>
        </g>
        <use href="#train" x="960"/>
        <path transform="translate(1920 0)" d="M16 60L-113 40V98L16 70Z" fill="url(#beam)"/>
      </g>
    </g>"""


def compass():
    # Project the rotating needle onto the tilted plane of the compass dial.
    return image("glass.png", 960, 236) + """
    <style>
      @keyframes find-north {
        0%{transform:rotate(-34deg);animation-timing-function:ease-in}
        12%{transform:rotate(-48deg);animation-timing-function:ease-in}
        39%{transform:rotate(134deg);animation-timing-function:ease-out}
        70%{transform:rotate(351deg);animation-timing-function:ease-in-out}
        80%{transform:rotate(317deg);animation-timing-function:ease-in-out}
        90%{transform:rotate(329deg);animation-timing-function:ease-in-out}
        100%{transform:rotate(326deg)}
      }
      .needle{animation:find-north 5s infinite}
      @keyframes flame{50%{opacity:.68}}
      .lantern{opacity:.2;animation:flame 1.6s steps(7) infinite}
    </style>
    <defs>
      <radialGradient id="amber"><stop stop-color="#fffab7"/>
        <stop offset="1" stop-color="#ff8c28" stop-opacity="0"/>
      </radialGradient>
    </defs>
    <circle cx="867" cy="84" r="52" fill="url(#amber)" class="lantern"/>
    <path d="M687 124V91H693V124" fill="#efb055"/>
    <g transform="translate(690 92) scale(1 .58)">
      <circle r="69" fill="none" stroke="#8dc5eb" opacity=".6" stroke-width="5" stroke-dasharray="2 11.55"/>
      <g transform="rotate(-34)" class="needle">
        <path d="M-70 0L0-18 70 0 0 18Z" fill="#142043" stroke="#19203e" stroke-width="5"/>
        <path d="M0-18L70 0 0 18Z" fill="#ff3854"/>
        <path d="M0 0H70L0 18Z" fill="#b40a34"/>
        <path d="M0-18L-70 0 0 18Z" fill="#fff3d5"/>
        <path d="M0 0H-70L0 18Z" fill="#82b4de"/>
        <path d="M-59-2L0-18 59-2" fill="none" stroke="#fff2a6" stroke-width="2"/>
      </g>
    </g>
    <circle cx="690" cy="92" r="9" fill="#8c4122" stroke="#301929" stroke-width="3"/>
    <circle cx="690" cy="90" r="7" fill="#ffb62e"/>
    <path d="M686 88h6v4h-6z" fill="#fffad6"/>"""


def scan():
    motes = "".join(
        f'<g transform="translate({x} {y})"><rect class="mote" width="5" height="5" '
        f'fill="#ecffff" style="animation-delay:-{i*.37:.2f}s"/></g>'
        for i, (x, y) in enumerate(((494, 129), (523, 93), (557, 127), (600, 114),
                                     (627, 146), (671, 122), (708, 105), (740, 98))))
    return image("scan-notes.png", 960, 236) + """
    <style>
      @keyframes read {
        0%{transform:translateY(-15px);opacity:0}
        12%,73%{opacity:1}
        88%,100%{transform:translateY(150px);opacity:0}
      }
      @keyframes lift {
        0%{transform:translateY(0);opacity:0}
        30%{opacity:1}
        100%{transform:translateY(-92px);opacity:0}
      }
      .reader{animation:read 3.6s linear infinite;opacity:0}
      .mote{animation:lift 2.8s steps(26) infinite;opacity:0}
    </style>
    <defs>
      <clipPath id="pages">
        <path d="M456 149L513 42Q580 36 627 72Q678 29 762 40L717 163Q638 142 600 174Q556 141 456 149Z"/>
      </clipPath>
      <linearGradient id="sweep" x2="0%" y2="100%">
        <stop stop-color="#04ffc9" stop-opacity="0"/><stop offset="1" stop-color="#bdffff" stop-opacity=".86"/>
      </linearGradient>
    </defs>
    <g clip-path="url(#pages)">
      <g class="reader">
        <path d="M421-18Q562-12 605 9Q668-22 783-19V43Q668 32 605 67Q562 39 421 43Z" fill="url(#sweep)"/>
        <path d="M421 43Q562 39 605 67Q668 32 783 43" fill="none" stroke="#faffb7" stroke-width="6"/>
        <path d="M421 47Q562 43 605 71Q668 36 783 47" fill="none" stroke="#00e6be" stroke-width="3"/>
      </g>
    </g>""" + motes


def marsh():
    flock = ""
    for dx, dy, size, delay in ((0, 0, 1, 0), (-39, 12, .8, .24), (-75, -5, .7, .43)):
        flock += f"""
        <g transform="translate({dx} {dy}) scale({size})" fill="#271843">
          <path d="M-7-1h14v3H-7Z"/>
          <g class="wings" style="animation-delay:-{delay}s">
            <path d="M0 1L-5-6H-10L-15-10H-7L0-4L7-10H15L10-6H5Z"/>
          </g>
        </g>"""
    return image("field-notes.png", 960, 236) + """
    <style>
      @keyframes flight {
        0%{transform:translate(289px,95px);opacity:0}
        30%,73%{opacity:1}
        100%{transform:translate(549px,35px);opacity:0}
      }
      @keyframes flap {50%{transform:scaleY(-.7)}}
      @keyframes ripple {
        0%{transform:scale(.25);opacity:0}
        24%{opacity:1}
        100%{transform:scale(1.4);opacity:0}
      }
      .flock{animation:flight 8s linear infinite;opacity:0}
      .wings{animation:flap .9s steps(5) infinite}
      .ring{animation:ripple 3.6s linear infinite;opacity:0}
    </style>
    <g class="flock">""" + flock + """</g>
    <g transform="translate(683 213)" fill="none" stroke-width="2.5">
      <ellipse class="ring" rx="57" ry="9" stroke="#fff5b8"/>
      <ellipse class="ring" rx="57" ry="9" stroke="#ffc8da" style="animation-delay:-1.8s"/>
    </g>"""
