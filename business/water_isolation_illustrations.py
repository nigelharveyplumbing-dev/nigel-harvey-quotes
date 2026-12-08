"""Accessible, original schematic illustrations for the public water-isolation guide.

These are simplified diagrams, not photographs or product-specific instructions.
No files from the internal application are read or used.
"""
from html import escape

_FRAME = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 275" role="img" aria-label="{label}" focusable="false">
<rect x="1" y="1" width="758" height="273" rx="14" fill="#f4f8fa" stroke="#cad9df" stroke-width="2"/>
{drawing}
</svg>"""

_SCENES = {
    "stopcock": (
        "Typical internal brass stop tap on a water pipe",
        """<text x="30" y="39" fill="#17394b" font-size="21" font-weight="bold">Typical internal stop tap</text>
<path d="M80 174 H315 M445 174 H680" stroke="#b9794a" stroke-width="22" stroke-linecap="round"/>
<rect x="309" y="153" width="142" height="42" rx="10" fill="#bd9551" stroke="#78602d" stroke-width="5"/>
<rect x="365" y="102" width="30" height="60" rx="7" fill="#bd9551" stroke="#78602d" stroke-width="4"/>
<rect x="315" y="87" width="130" height="17" rx="8" fill="#bd9551" stroke="#78602d" stroke-width="4"/>
<path d="M120 213 H640" stroke="#a5b7c0" stroke-width="2" stroke-dasharray="7 7"/>
<text x="380" y="248" text-anchor="middle" font-size="19" fill="#36576a">Often near where the mains pipe enters the home</text>"""
    ),
    "close_stopcock": (
        "Stop tap handle turned clockwise to close, without forcing",
        """<text x="30" y="39" fill="#17394b" font-size="21" font-weight="bold">Close clockwise — do not force</text>
<path d="M90 176 H318 M440 176 H665" stroke="#b9794a" stroke-width="22" stroke-linecap="round"/>
<rect x="313" y="154" width="136" height="44" rx="10" fill="#bd9551" stroke="#78602d" stroke-width="5"/>
<rect x="365" y="105" width="30" height="54" rx="7" fill="#bd9551" stroke="#78602d" stroke-width="4"/>
<rect x="319" y="92" width="122" height="15" rx="8" fill="#bd9551" stroke="#78602d" stroke-width="4"/>
<path d="M290 93 A98 98 0 0 1 462 98" fill="none" stroke="#1b6478" stroke-width="9" stroke-linecap="round"/>
<path d="M446 82 L474 107 L482 76 Z" fill="#1b6478"/>
<text x="380" y="248" text-anchor="middle" font-size="19" fill="#36576a">Turn gently until closed</text>"""
    ),
    "isolation_valve": (
        "Service valve slots in line with pipe for usually on, across pipe for usually off",
        """<text x="35" y="35" font-size="21" font-weight="bold" fill="#17394b">Small screwdriver-operated service valves</text>
<rect x="25" y="57" width="341" height="183" rx="10" fill="#e5f4ec"/>
<rect x="393" y="57" width="341" height="183" rx="10" fill="#faece8"/>
<path d="M55 145 H335 M422 145 H706" stroke="#b9794a" stroke-width="17"/>
<rect x="165" y="123" width="63" height="44" rx="6" fill="#a7b0b8" stroke="#596774" stroke-width="3"/>
<circle cx="196" cy="145" r="15" fill="#dbe3e8" stroke="#586772" stroke-width="3"/>
<path d="M183 145 H209" stroke="#3c4b59" stroke-width="6" stroke-linecap="round"/>
<rect x="533" y="123" width="63" height="44" rx="6" fill="#a7b0b8" stroke="#596774" stroke-width="3"/>
<circle cx="564" cy="145" r="15" fill="#dbe3e8" stroke="#586772" stroke-width="3"/>
<path d="M564 132 V158" stroke="#3c4b59" stroke-width="6" stroke-linecap="round"/>
<text x="196" y="102" font-size="22" fill="#125d37" text-anchor="middle" font-weight="bold">USUALLY ON</text>
<text x="564" y="102" font-size="22" fill="#943c2a" text-anchor="middle" font-weight="bold">USUALLY OFF</text>
<text x="196" y="207" font-size="17" fill="#26465b" text-anchor="middle">Slot in line with pipe</text>
<text x="564" y="207" font-size="17" fill="#26465b" text-anchor="middle">Slot across pipe</text>"""
    ),
    "appliance_valve": (
        "Typical washing-machine appliance water valve with lever across pipe to isolate",
        """<text x="28" y="36" font-size="21" font-weight="bold" fill="#17394b">Typical appliance supply valve</text>
<rect x="460" y="63" width="215" height="170" rx="12" fill="#e0e8ee" stroke="#587282" stroke-width="5"/>
<circle cx="568" cy="157" r="57" fill="#fff" stroke="#6f8896" stroke-width="8"/>
<circle cx="568" cy="157" r="34" fill="#d4e6ec" stroke="#85a2ae" stroke-width="4"/>
<path d="M236 61 V230" stroke="#b9794a" stroke-width="19" stroke-linecap="round"/>
<rect x="219" y="112" width="34" height="46" rx="6" fill="#adbdc7" stroke="#5c7888" stroke-width="3"/>
<rect x="232" y="124" width="94" height="14" rx="6" fill="#20648b" stroke="#123a57" stroke-width="2"/>
<path d="M251 149 C335 160 332 191 459 191" fill="none" stroke="#899ca7" stroke-width="13" stroke-dasharray="8 6"/>
<text x="31" y="85" font-size="18" fill="#36576a">Handle across pipe</text>
<path d="M207 91 L252 119" stroke="#36576a" stroke-width="3"/>
<text x="28" y="259" font-size="18" fill="#36576a">Valve arrangements vary; follow any markings</text>"""
    ),
    "cold_tap": (
        "Cold tap opened after isolation to release pressure, with water draining into a sink",
        """<text x="30" y="38" fill="#17394b" font-size="21" font-weight="bold">Release remaining pressure at a cold tap</text>
<path d="M100 187 H670 V216 H100 Z" fill="#d9e7eb" stroke="#748d98" stroke-width="5"/>
<path d="M290 182 V100 Q290 75 325 75 H405 Q443 75 443 111 V135" fill="none" stroke="#8d9ca5" stroke-width="27" stroke-linecap="round"/>
<path d="M262 108 H318" stroke="#697a85" stroke-width="11" stroke-linecap="round"/>
<path d="M443 145 V175" stroke="#2c8eb5" stroke-width="8" stroke-linecap="round" stroke-dasharray="12 11"/>
<path d="M448 205 Q468 223 488 205" fill="none" stroke="#80adb9" stroke-width="3"/>
<text x="520" y="107" fill="#36576a" font-size="20">Open cold tap</text>
<text x="520" y="135" fill="#36576a" font-size="17">if safe to do so</text>
<text x="380" y="253" text-anchor="middle" font-size="18" fill="#36576a">Water may still drain from pipework</text>"""
    ),
    "contain_leak": (
        "Bucket and towel catching drips beneath leaking pipe while avoiding electrical hazards",
        """<text x="30" y="40" fill="#17394b" font-size="21" font-weight="bold">Contain drips while arranging help</text>
<path d="M150 105 H630" stroke="#b9794a" stroke-width="20" stroke-linecap="round"/>
<path d="M370 105 L388 119 L400 105" fill="none" stroke="#9c643d" stroke-width="8"/>
<path d="M389 137 Q374 157 390 168 Q408 156 389 137 Z" fill="#3394c4"/>
<path d="M390 175 Q379 195 392 203 Q408 190 390 175 Z" fill="#3394c4"/>
<path d="M285 197 H498 L474 255 H307 Z" fill="#8eb4c3" stroke="#32617a" stroke-width="5"/>
<path d="M285 196 Q390 217 498 196" fill="none" stroke="#32617a" stroke-width="6"/>
<path d="M285 201 Q255 215 262 246" fill="none" stroke="#6b929c" stroke-width="6"/>
<rect x="515" y="233" width="138" height="22" rx="10" fill="#d9e4e8" stroke="#91a5ad" stroke-width="2"/>
<text x="30" y="73" font-size="17" fill="#36576a">Only approach when safe and away from electrics</text>"""
    ),
}

def illustration_html(key: str) -> str:
    item = _SCENES.get(key)
    if item is None:
        return ""
    label, drawing = item
    svg = _FRAME.format(label=escape(label, quote=True), drawing=drawing)
    return ('<figure class="advice-instruction-figure">' + svg
            + '<figcaption>Illustration: ' + escape(label)
            + '. Typical fittings vary by property.</figcaption></figure>')
