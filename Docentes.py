import json
import xml.etree.ElementTree as ET
import yaml # type: ignore
from typing import List, Dict
import os
import subprocess

# ----------------------- RUTA DONDE GUARDARA LOS ARCHIVOS -----------------------
carpeta = r"C:\Users\betik\Desktop\Abigail\Saber Hacer 3"
os.makedirs(carpeta, exist_ok=True)
4

# ----------------------- DATOS DE DOCENTES -----------------------
Docente = Dict[str, str]

docentes: List[Docente] = [
    {'numero_empleado': '1001', 'especialidad': 'Redes', 'nombre': 'Jose Luis Flores Leandro'},
    {'numero_empleado': '1002', 'especialidad': 'Redes', 'nombre': 'Javier Enrique Guzman Aleman'},
    {'numero_empleado': '1004', 'especialidad': 'Redes', 'nombre': 'David Arroyo Lopez'},
    {'numero_empleado': '1005', 'especialidad': 'Redes', 'nombre': 'Luis Alejandro Esquivel Rodriguez'},
    {'numero_empleado': '1006', 'especialidad': 'Desarrollo de Software', 'nombre': 'Alan de Jesus Diaz Flores'},
    {'numero_empleado': '1007', 'especialidad': 'Desarrollo de Software', 'nombre': 'Belen Ligas Ortega'},
    {'numero_empleado': '1008', 'especialidad': 'Desarrollo de Software', 'nombre': 'Maria Azucena Vallejo Casas'},
    {'numero_empleado': '1009', 'especialidad': 'Desarrollo de Software', 'nombre': 'David Lopez Belmares'},
    {'numero_empleado': '1010', 'especialidad': 'Entornos Virtuales', 'nombre': 'Patricia Guadalupe Mora Gonzales'},
    {'numero_empleado': '1011', 'especialidad': 'Entornos Virtuales', 'nombre': 'Gabriel Alejandro Reyes Morales'},
    {'numero_empleado': '1012', 'especialidad': 'Matematicas', 'nombre': 'Javier Ezquivel Rodriguez'},
    {'numero_empleado': '1013', 'especialidad': 'Matematicas', 'nombre': 'Olga Maricela Hernandez Aguilar'}
]

# ----------------------- FUNCION PARA ABRIR EDGE -----------------------
def abrir_en_edge(path: str):
    edge1 = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
    edge2 = r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
    edge = edge1 if os.path.exists(edge1) else edge2
    subprocess.Popen([edge, path])

# ----------------------- FUNCIONES PARA GUARDAR -----------------------
def guardar_json():
    path = os.path.join(carpeta, "docentes_edificio2.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(docentes, f, ensure_ascii=False, indent=2)
    print("\nJSON generado en:", path)
    abrir_en_edge(path)

def guardar_yaml():
    path = os.path.join(carpeta, "docentes_edificio2.yaml")
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(docentes, f, allow_unicode=True, sort_keys=False)
    print("\nYAML generado en:", path)
    abrir_en_edge(path)

def docentes_to_xml_element(docentes: List[Docente]) -> ET.Element:
    root = ET.Element('docentes')
    for d in docentes:
        doc_el = ET.SubElement(root, 'docente')
        ET.SubElement(doc_el, 'numero_empleado').text = d['numero_empleado']
        ET.SubElement(doc_el, 'especialidad').text = d['especialidad']
        ET.SubElement(doc_el, 'nombre').text = d['nombre']
    return root

def guardar_xml():
    path = os.path.join(carpeta, "docentes_edificio2.xml")
    root = docentes_to_xml_element(docentes)
    tree = ET.ElementTree(root)
    tree.write(path, encoding="utf-8", xml_declaration=True)
    print("\nXML generado en:", path)
    abrir_en_edge(path)

# ----------------------- MENU INTERACTIVO -----------------------
if __name__ == "__main__":

    while True:
        print("\n¿QUÉ FORMATO QUIERES GENERAR?")
        print("1) JSON")
        print("2) XML")
        print("3) YAML")
        print("4) LOS 3 FORMATOS")
        print("q) Salir")

        opcion = input("Selecciona opción: ").strip().lower()

        if opcion == "1":
            guardar_json()
        elif opcion == "2":
            guardar_xml()
        elif opcion == "3":
            guardar_yaml()
        elif opcion == "4":
            guardar_json()
            guardar_xml()
            guardar_yaml()
            print("\nSe generaron y abrieron los 3 formatos en Edge.")
        elif opcion == "q":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intenta otra vez.")