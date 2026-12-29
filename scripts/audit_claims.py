#!/usr/bin/env python3
"""
audit_claims.py - Script de Auditoría Continua y Verificación de Hipótesis
Repositorio: Cuba-Narratives
Objetivo: Garantizar integridad de datos, consistencia metodológica y trazabilidad de claims.
"""

import json
import os
import sys
import re
from collections import Counter

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

WORKSPACE_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(WORKSPACE_ROOT, "data")
INDICADORES_FILE = os.path.join(DATA_DIR, "indicadores.json")
BITACORA_FILE = os.path.join(DATA_DIR, "bitacora.json")
FUENTES_MD = os.path.join(WORKSPACE_ROOT, "Fuentes.md")
README_MD = os.path.join(WORKSPACE_ROOT, "README.md")
INDEX_HTML = os.path.join(WORKSPACE_ROOT, "index.html")

def log(msg, level="INFO"):
    icons = {"INFO": "ℹ️", "SUCCESS": "✅", "WARNING": "⚠️", "ERROR": "❌"}
    print(f"{icons.get(level, '')} [{level}] {msg}")

def check_json_files():
    errors = 0
    if not os.path.exists(INDICADORES_FILE):
        log(f"Archivo no encontrado: {INDICADORES_FILE}", "ERROR")
        return False
    if not os.path.exists(BITACORA_FILE):
        log(f"Archivo no encontrado: {BITACORA_FILE}", "ERROR")
        return False

    # Validar indicadores
    with open(INDICADORES_FILE, "r", encoding="utf-8") as f:
        try:
            indicadores_data = json.load(f)
            log("indicadores.json es un JSON válido", "SUCCESS")
        except Exception as e:
            log(f"Error parseando indicadores.json: {e}", "ERROR")
            return False

    required_ind_keys = ["id", "indicador", "valor_nominal", "fuente_primaria", "sesgo_fuente", "convergencia"]
    ind_list = indicadores_data.get("indicadores", [])
    log(f"Validando {len(ind_list)} indicadores cuantitativos...")
    for idx, item in enumerate(ind_list):
        for key in required_ind_keys:
            if key not in item:
                log(f"Indicador #{idx} ({item.get('id', 'sin-id')}) carece del campo obligatorio '{key}'", "ERROR")
                errors += 1

    # Validar bitácora
    with open(BITACORA_FILE, "r", encoding="utf-8") as f:
        try:
            bitacora_data = json.load(f)
            log("bitacora.json es un JSON válido", "SUCCESS")
        except Exception as e:
            log(f"Error parseando bitacora.json: {e}", "ERROR")
            return False

    required_bit_keys = ["id", "fecha", "categoria", "titulo", "fuentes", "impacto_hipotesis"]
    hitos_list = bitacora_data.get("hitos", [])
    log(f"Validando {len(hitos_list)} hitos periodísticos en la bitácora...")
    hito_ids = []
    for idx, item in enumerate(hitos_list):
        hito_id = item.get('id', f'sin-id-#{idx}')
        hito_ids.append(hito_id)
        for key in required_bit_keys:
            if key not in item:
                log(f"Hito #{idx} ({hito_id}) carece del campo obligatorio '{key}'", "ERROR")
                errors += 1

    # Detectar duplicidades de identificadores de hito
    if len(hito_ids) != len(set(hito_ids)):
        from collections import Counter
        dups = [h for h, c in Counter(hito_ids).items() if c > 1]
        log(f"Hitos duplicados en bitácora: {dups}", "ERROR")
        errors += len(dups)
    else:
        log("No hay identificadores de hito duplicados", "SUCCESS")

    # Validar estructura de evidencias (trazabilidad de 8 campos) cuando exista
    required_ev_keys = [
        "identificador", "referencia_documental", "fuente_original",
        "fecha_publicacion", "fecha_acontecimiento", "declaracion",
        "perspectiva_e_intereses", "evidencias_independientes",
        "estado_verificacion", "observaciones"
    ]
    ev_errors = 0
    for idx, item in enumerate(hitos_list):
        if "evidencias" not in item:
            continue
        ev_list = item.get("evidencias", [])
        log(f"Validando {len(ev_list)} evidencias del hito {item.get('id')}", "INFO")
        for ev_idx, ev in enumerate(ev_list):
            for key in required_ev_keys:
                if key not in ev:
                    log(f"Hito {item.get('id')} evidencia #{ev_idx} carece del campo obligatorio '{key}'", "ERROR")
                    ev_errors += 1
    if ev_errors == 0 and any("evidencias" in it for it in hitos_list):
        log("Todas las evidencias contienen los campos de trazabilidad obligatorios", "SUCCESS")
    errors += ev_errors

    return errors == 0

def check_html_integrity():
    if not os.path.exists(INDEX_HTML):
        log(f"index.html no encontrado en {INDEX_HTML}", "ERROR")
        return False

    with open(INDEX_HTML, "r", encoding="utf-8") as f:
        html_content = f.read()

    checks = [
        ("Sección Bitácora id='bitacora'", 'id="bitacora"' in html_content),
        ("Filtros interactivos de bitácora", 'class="bitacora-filter-btn' in html_content),
        ("Contraste GAESA 40% (balances reales)", "40%" in html_content),
        ("Contraste GAESA 70% (estimación exilio)", "70%" in html_content),
        ("Referencia a sanciones Sept 2026 (SecState Marco Rubio)", "Rubio" in html_content or "14404" in html_content or "Banco Exterior de Cuba" in html_content),
        ("Contraste ocupación hotelera ONEI / Monreal", "ocupación" in html_content or "hotelera" in html_content or "Monreal" in html_content)
    ]

    all_passed = True
    for desc, passed in checks:
        if passed:
            log(f"Verificación de integración HTML: {desc}", "SUCCESS")
        else:
            log(f"Falta integración en HTML: {desc}", "WARNING")
            all_passed = False

    return all_passed

def check_i18n_html_rendering():
    """
    Valida que los elementos con data-i18n no contengan etiquetas HTML
    sin renderizar (porque textContent escapa HTML).
    También cruza claves de traducción con etiquetas HTML contra el
    atributo usado en el elemento HTML (data-i18n vs data-i18n-html).
    """
    if not os.path.exists(INDEX_HTML):
        log(f"index.html no encontrado para revisión de i18n", "ERROR")
        return False

    try:
        from html.parser import HTMLParser
    except ImportError:
        log("html.parser no disponible, saltando revisión de i18n", "WARNING")
        return True

    errors = 0

    with open(INDEX_HTML, "r", encoding="utf-8") as f:
        html_content = f.read()

    # Cargar traducciones para cruzar claves con etiquetas HTML
    translations_html_keys = set()
    for trans_file in ["data/indicadores.json", "data/bitacora.json"]:
        pass  # no aplicable

    # Leer las traducciones embebidas en index.html (bloque const translations = { ... })
    # Buscamos claves que contengan etiquetas HTML
    html_tag_pattern = re.compile(r'<[^>]+>')
    translation_key_pattern = re.compile(r'^\s{4}([a-zA-Z_][a-zA-Z0-9_]*):\s*"((?:[^"\\]|\\.)*)"', re.MULTILINE)

    # Extraer el bloque de traducciones JS
    js_start = html_content.find('const translations = {')
    js_end = html_content.find('};', js_start)
    translations_text = ""
    if js_start != -1 and js_end != -1:
        translations_text = html_content[js_start:js_end]

    # Encontrar claves de traducción que contienen etiquetas HTML
    translation_keys_with_html = set()
    for match in re.finditer(r'"([a-zA-Z_][a-zA-Z0-9_]*)"\s*:\s*"', translations_text):
        key = match.group(1)
        # Buscar el valor asociado (simplificado: buscar la clave seguida de valor con <br> u otra etiqueta)
        pass

    # Método más directo: buscar en el texto de traducciones valores con etiquetas HTML
    # y verificar si la clave correspondiente en el HTML usa data-i18n o data-i18n-html
    key_value_pattern = re.compile(r'"([a-zA-Z_][a-zA-Z0-9_]*)"\s*:\s*"((?:[^"\\]|\\.)*)"')
    for match in key_value_pattern.finditer(translations_text):
        key = match.group(1)
        value = match.group(2)
        # Decodificar secuencias de escape simples
        value_decoded = value.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t')
        if html_tag_pattern.search(value_decoded):
            translation_keys_with_html.add(key)

    if translation_keys_with_html:
        log(f"Claves de traducción con etiquetas HTML detectadas: {sorted(translation_keys_with_html)}", "INFO")

        # Verificar cada clave en el HTML: si usa data-i18n (textContent) en lugar de data-i18n-html (innerHTML)
        for key in sorted(translation_keys_with_html):
            # Buscar el elemento en el HTML que usa esta clave
            attr_i18n = f'data-i18n="{key}"'
            attr_i18n_html = f'data-i18n-html="{key}"'
            has_i18n = attr_i18n in html_content
            has_i18n_html = attr_i18n_html in html_content

            if has_i18n and not has_i18n_html:
                log(f"Clave '{key}' contiene etiquetas HTML pero usa data-i18n (textContent). Debe usar data-i18n-html para renderizarlas.", "ERROR")
                errors += 1
            elif has_i18n_html:
                log(f"Clave '{key}' usa data-i18n-html correctamente para etiquetas HTML.", "SUCCESS")

    # También escanear el DOM renderizado: elementos con data-i18n cuyo texto visible contenga
    # etiquetas HTML reales (ej. <br>, <em>, </div>) que no se renderizan con textContent.
    real_html_tag_pattern = re.compile(r'</?[a-zA-Z][^>]*>')

    class I18nScanner(HTMLParser):
        def __init__(self):
            super().__init__()
            self.stack = []  # pila de (tag, attrs_dict)
            self.errors = []
            self.void = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
            # Cada entrada en la pila de texto activa: (key, lista_de_textos)
            self.active_i18n = None  # key del elemento data-i18n actual (sin data-i18n-html)

        def handle_starttag(self, tag, attrs):
            attrs_dict = dict(attrs)
            self.stack.append((tag, attrs_dict))
            if 'data-i18n-html' in attrs_dict:
                # Este elemento renderiza HTML, no aplica validación de textContent
                self.active_i18n = None
            elif 'data-i18n' in attrs_dict:
                self.active_i18n = attrs_dict['data-i18n']
                self._i18n_text_parts = []
            else:
                # Si estamos dentro de un elemento data-i18n, heredar la clave
                pass

        def handle_endtag(self, tag):
            if self.stack and self.stack[-1][0] == tag:
                _, attrs_dict = self.stack.pop()
                # Si el elemento que se cierra es el que abrió el data-i18n activo, verificar
                if self.active_i18n is not None and 'data-i18n' in attrs_dict and attrs_dict['data-i18n'] == self.active_i18n:
                    full_text = ''.join(getattr(self, '_i18n_text_parts', [])).strip()
                    if real_html_tag_pattern.search(full_text):
                        self.errors.append(
                            f"Elemento con data-i18n='{self.active_i18n}' contiene etiquetas HTML sin renderizar: '{full_text[:90]}...'"
                        )
                    self.active_i18n = None
                    self._i18n_text_parts = []

        def handle_data(self, data):
            if self.active_i18n is not None:
                if not hasattr(self, '_i18n_text_parts'):
                    self._i18n_text_parts = []
                self._i18n_text_parts.append(data)

    scanner = I18nScanner()
    scanner.feed(html_content)
    for err in scanner.errors:
        log(err, "ERROR")
        errors += 1

    if errors == 0 and translation_keys_with_html:
        log("Todas las claves con etiquetas HTML usan data-i18n-html correctamente", "SUCCESS")

    return errors == 0

def main():
    print("=" * 60)
    print("🔍 AUDITORÍA DE DATOS, FUENTES E HIPÓTESIS — CUBA NARRATIVES")
    print("=" * 60)

    json_ok = check_json_files()
    html_ok = check_html_integrity()
    i18n_ok = check_i18n_html_rendering()

    print("-" * 60)
    if json_ok:
        log("Todos los esquemas de datos son válidos y consistentes.", "SUCCESS")
    else:
        log("Se encontraron errores en los datos estructurados.", "ERROR")
        sys.exit(1)

    if not html_ok:
        log("Advertencias pendientes de sincronización en index.html.", "WARNING")
    else:
        log("Integración y trazabilidad en index.html verificada con éxito.", "SUCCESS")

    if not i18n_ok:
        log("Errores de renderizado de i18n detectados (etiquetas HTML sin renderizar).", "ERROR")
        sys.exit(1)
    else:
        log("Renderizado de i18n verificado: sin etiquetas HTML sin renderizar.", "SUCCESS")

    print("=" * 60)

if __name__ == "__main__":
    main()
