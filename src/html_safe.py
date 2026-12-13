"""Helpers para gerar HTML seguro nos relatórios publicados no GitHub Pages.

Os relatórios misturam dados raspados (Status Invest, Fundamentus, Yahoo) e
texto gerado por IA. Qualquer um desses textos pode conter "<", aspas ou até
"</script>", então tudo que entra no HTML passa por aqui.
"""
import html
import json


def esc(value) -> str:
    """Escapa texto para corpo de HTML ou valor de atributo entre aspas."""
    if value is None:
        return ""
    return html.escape(str(value), quote=True)


def js_json(value, **kwargs) -> str:
    """json.dumps seguro para embutir dentro de <script>...</script>.

    Troca <, > e & por escapes unicode para que um texto com "</script>"
    não feche a tag, e escapa U+2028/U+2029, que quebram strings JS antigas.
    """
    kwargs.setdefault("ensure_ascii", False)
    out = json.dumps(value, **kwargs)
    return (
        out.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace(" ", "\\u2028")
        .replace(" ", "\\u2029")
    )


def js_attr(value) -> str:
    """Literal JS seguro dentro de um atributo HTML, ex.: onclick="f({js_attr(x)})"."""
    return html.escape(json.dumps(str(value)), quote=True)
