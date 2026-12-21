import random
from datetime import date, timedelta, datetime
import math
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

DEFAULT_JUGADORES = []
DEFAULT_CONFIG = {} 

#Si se desea usar valores por defecto,
# descomentar las siguientes lineas
# Valores por defecto 
# DEFAULT_JUGADORES = [
#     ("Joaquín Gómez", 1.3, 70, 0.85),
#     ("José Martínez", 1.1, 75, 0.95),
# ]

# DEFAULT_CONFIG = {
#     "PARTIDOS_TEMPORADA":34,
#     "FECHA_INICIO": date(2025, 11, 24),
#     "LAMBDA_BASE_MEDIA": 0.05,
#     "PESO_ENTRENAMIENTO": 0.005,
#     "PESO_MINUTOS_JUGADOS": 0.001,
#     "MIN_DIAS_BAJA": 1,
#     "MAX_DIAS_BAJA": 15
# } 

# Lógica de simulación 
class Simulador:
    def __init__(self, config=None, jugadores=None):
        self.config = config.copy() if config else DEFAULT_CONFIG.copy()
        # Asegurar FECHA_INICIO es objecto date
        if isinstance(self.config.get("FECHA_INICIO"), str):
            try:
                self.config["FECHA_INICIO"] = datetime.strptime(self.config["FECHA_INICIO"], "%Y-%m-%d").date()
            except Exception:
                # fallback
                self.config["FECHA_INICIO"] = DEFAULT_CONFIG["FECHA_INICIO"]
        self.jugadores = jugadores if jugadores else DEFAULT_JUGADORES.copy()

    def simular_dias_baja(self):
        return random.randint(int(self.config["MIN_DIAS_BAJA"]), int(self.config["MAX_DIAS_BAJA"]))

    def calcular_riesgo_lesion(self, factor_resistencia, carga_entrenamiento, minutos_jugados):
        riesgo_lambda = (float(self.config["LAMBDA_BASE_MEDIA"]) / float(factor_resistencia)) + \
                        (float(carga_entrenamiento) * float(self.config["PESO_ENTRENAMIENTO"])) + \
                        (float(minutos_jugados) * float(self.config["PESO_MINUTOS_JUGADOS"]))
        prob_lesion_semanal = 1 - math.exp(-riesgo_lambda)
        return riesgo_lambda, prob_lesion_semanal

    def simular_jugador(self, nombre, factor_resistencia, minutos_media_partido, prob_jugar_partido):
        registro_temporada = []
        dias_activo_jugador = 0
        dias_baja_total = 0
        minutos_jugados_total = 0
        dias_baja_actual = 0
        fecha_actual = self.config["FECHA_INICIO"]
        lesiones_historial = []

        for semana in range(1, int(self.config["PARTIDOS_TEMPORADA"]) + 1):
            carga_entrenamiento_semanal = 0
            minutos_jugados_semanales = 0
            log_semana = {
                "Jugador": nombre,
                "Semana": semana,
                "Fecha_Inicio_Semana": fecha_actual.strftime('%Y-%m-%d'),
                "Dias_Entrenamiento_Real": 0,
                "Minutos_Jugados_Partido": 0,
                "Lesion_Esta_Semana": False,
                "Dias_Baja_Inicio": 0,
                "Dia_Lesion": None
            }

            for dia_indice in range(7):
                # Recuperación
                if dias_baja_actual > 0:
                    dias_baja_actual -= 1
                    fecha_actual += timedelta(days=1)
                    continue

                # Entrenamiento Lun-Vie
                if dia_indice < 5:
                    if random.random() < 0.95:
                        carga_entrenamiento_semanal += 1
                        dias_activo_jugador += 1
                # Partido domingo
                elif fecha_actual.weekday() == 6:
                    if random.random() < prob_jugar_partido:
                        minutos_jugados = max(0, min(90, round(random.normalvariate(minutos_media_partido, 10))))
                    else:
                        minutos_jugados = 0
                    minutos_jugados_semanales = minutos_jugados
                    minutos_jugados_total += minutos_jugados
                    if minutos_jugados > 0:
                        dias_activo_jugador += 1

                    riesgo_lambda, prob_lesion_semanal = self.calcular_riesgo_lesion(
                        factor_resistencia, carga_entrenamiento_semanal, minutos_jugados_semanales
                    )
                    if random.random() < prob_lesion_semanal:
                        dias_baja_obtenidos = self.simular_dias_baja()
                        dias_baja_actual = dias_baja_obtenidos
                        dias_baja_total += dias_baja_obtenidos
                        log_semana["Lesion_Esta_Semana"] = True
                        log_semana["Dias_Baja_Inicio"] = dias_baja_obtenidos
                        log_semana["Dia_Lesion"] = fecha_actual.strftime('%Y-%m-%d')
                        lesiones_historial.append({
                            "Semana": semana,
                            "Fecha": log_semana["Dia_Lesion"],
                            "Dias_Baja": dias_baja_obtenidos,
                            "Riesgo_Lambda": round(riesgo_lambda, 4)
                        })
                fecha_actual += timedelta(days=1)

            log_semana["Dias_Entrenamiento_Real"] = carga_entrenamiento_semanal
            log_semana["Minutos_Jugados_Partido"] = minutos_jugados_semanales
            registro_temporada.append(log_semana)

        dias_temporada = int(self.config["PARTIDOS_TEMPORADA"]) * 7
        dias_descanso = dias_temporada - dias_activo_jugador - dias_baja_total
        horas = minutos_jugados_total // 60
        minutos = minutos_jugados_total % 60
        tiempo_jugado_formato = f"{horas:02d}:{minutos:02d}:00"

        resultados_finales = {
            "Jugador": nombre,
            "Factor_Resistencia": factor_resistencia,
            "Total_Lesiones": len(lesiones_historial),
            "Total_Dias_Baja": dias_baja_total,
            "Total_Minutos_Jugados_Int": minutos_jugados_total,
            "Total_Minutos_Formato": tiempo_jugado_formato,
            "Total_Dias_Entrenamiento": sum(log["Dias_Entrenamiento_Real"] for log in registro_temporada),
            "Total_Dias_Activos": dias_activo_jugador,
            "Total_Dias_Descanso": dias_descanso,
            "Historial_Lesiones": lesiones_historial
        }
        return resultados_finales, registro_temporada

    def ejecutar_simulacion(self, progreso_callback=None):
        resultados_jugadores = []
        registros_semanales_todos = []

        total = len(self.jugadores)
        for i, perfil in enumerate(self.jugadores):
            nombre = perfil[0]
            factor_r = perfil[1]
            min_med = perfil[2]
            prob_jugar = perfil[3]
            if progreso_callback:
                progreso_callback(i+1, total, nombre)
            res_finales, reg_semanal = self.simular_jugador(nombre, factor_r, min_med, prob_jugar)
            for log in reg_semanal:
                log['Jugador'] = nombre
                registros_semanales_todos.append(log)
            resultados_jugadores.append(res_finales)
        return resultados_jugadores, registros_semanales_todos

# Utilidades para leer Excel con flexibilidad
def leer_excel_config_y_jugadores(ruta):
    """
    Intenta leer el archivo Excel en busca de:
    - Hoja 'CONFIG' con Key/Value o una fila con claves.
    - Hoja 'JUGADORES' con columnas Nombre, Factor_Resistencia, Minutos_Media_Partido, Probabilidad_Jugar_Partido
    Devuelve (config_dict, lista_jugadores)
    """
    xls = pd.ExcelFile(ruta)
    config = {}
    jugadores = []

    # Leer CONFIG
    if "CONFIG" in xls.sheet_names:
        dfc = pd.read_excel(xls, "CONFIG", dtype=str).fillna('')
        # Si tiene al menos 2 columnas y la primera columna se llama Key/Clave
        if dfc.shape[1] >= 2:
            # tomar primeras dos columnas como key/value
            keys = dfc.iloc[:,0].astype(str).str.strip()
            vals = dfc.iloc[:,1].astype(str).str.strip()
            for k, v in zip(keys, vals):
                if not k:
                    continue
                # Tratamiento de tipos básicos
                if k.upper() == "FECHA_INICIO":
                    try:
                        config[k.upper()] = datetime.strptime(v, "%Y-%m-%d").date()
                    except Exception:
                        try:
                            config[k.upper()] = pd.to_datetime(v).date()
                        except Exception:
                            config[k.upper()] = v
                elif k.upper() in ["PARTIDOS_TEMPORADA","MIN_DIAS_BAJA","MAX_DIAS_BAJA"]:
                    try:
                        config[k.upper()] = int(float(v))
                    except Exception:
                        config[k.upper()] = v
                else:
                    try:
                        config[k.upper()] = float(v) if '.' in v or 'e' in v.lower() else int(v)
                    except Exception:
                        config[k.upper()] = v
        else:
            # si es una fila de cabecera con valores en la siguiente fila
            d = dfc.to_dict(orient='list')
            for key, vals in d.items():
                if len(vals) > 0:
                    config[key.upper()] = vals[0]
    else:
        # intentar usar primera hoja si parece contener parámetros
        pass

    # Leer JUGADORES: buscar hoja con 'JUGADORES' o la primera hoja con columnas esperadas
    sheet_jug = None
    if "JUGADORES" in xls.sheet_names:
        sheet_jug = "JUGADORES"
    else:
        # buscar hoja que contenga columna 'Nombre' o similar
        for s in xls.sheet_names:
            dftemp = pd.read_excel(xls, s)
            cols = [c.lower() for c in dftemp.columns]
            if any('nombre' in c for c in cols):
                sheet_jug = s
                break
    if sheet_jug:
        dfj = pd.read_excel(xls, sheet_jug).fillna('')
        # Intentar normalizar nombres de columnas
        colmap = {}
        for c in dfj.columns:
            lc = c.lower()
            if 'nombre' in lc:
                colmap[c] = 'Nombre'
            elif 'resistencia' in lc:
                colmap[c] = 'Factor_Resistencia'
            elif 'minut' in lc:
                colmap[c] = 'Minutos_Media_Partido'
            elif 'prob' in lc:
                colmap[c] = 'Probabilidad_Jugar_Partido'
        dfj = dfj.rename(columns=colmap)
        required = ['Nombre','Factor_Resistencia','Minutos_Media_Partido','Probabilidad_Jugar_Partido']
        if all(c in dfj.columns for c in required):
            for _, row in dfj.iterrows():
                try:
                    jugadores.append((
                        str(row['Nombre']),
                        float(row['Factor_Resistencia']),
                        float(row['Minutos_Media_Partido']),
                        float(row['Probabilidad_Jugar_Partido'])
                    ))
                except Exception:
                    # intentar conversión flexible
                    try:
                        jugadores.append((
                            str(row.get('Nombre','')),
                            float(row.get('Factor_Resistencia',1.0)),
                            float(row.get('Minutos_Media_Partido',0)),
                            float(row.get('Probabilidad_Jugar_Partido',0))
                        ))
                    except Exception:
                        continue
    return config, jugadores

# Interfaz gráfica con tkinter
class AppGUI:
    def __init__(self, root):
        self.root = root
        root.title("Simulador de Lesiones - ITSVA (Interfaz)")
        root.geometry("1100x700")

        self.config = DEFAULT_CONFIG.copy()
        self.jugadores = DEFAULT_JUGADORES.copy()
        self.simulador = Simulador(config=self.config, jugadores=self.jugadores)

        # Frames principales
        frm_top = ttk.Frame(root, padding=8)
        frm_top.pack(side=tk.TOP, fill=tk.X)

        frm_left = ttk.Frame(root, padding=8)
        frm_left.pack(side=tk.LEFT, fill=tk.Y)

        frm_right = ttk.Frame(root, padding=8)
        frm_right.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

        # Top: botones
        btn_cargar = ttk.Button(frm_top, text="Cargar Excel (CONFIG + JUGADORES)", command=self.cargar_excel)
        btn_cargar.pack(side=tk.LEFT, padx=4)

        btn_editar_conf = ttk.Button(frm_top, text="Editar Config", command=self.abrir_editor_config)
        btn_editar_conf.pack(side=tk.LEFT, padx=4)

        btn_simular = ttk.Button(frm_top, text="Ejecutar Simulación", command=self.ejecutar_simulacion_gui)
        btn_simular.pack(side=tk.LEFT, padx=4)

        btn_export = ttk.Button(frm_top, text="Exportar a Excel", command=self.exportar_resultados)
        btn_export.pack(side=tk.LEFT, padx=4)

        # Left: lista de jugadores & historial
        lbl_jug = ttk.Label(frm_left, text="Jugadores (perfil):")
        lbl_jug.pack(anchor='w')
        self.tree_jug = ttk.Treeview(frm_left, columns=("Nombre","Res","Min","Pj"), show='headings', height=20)
        self.tree_jug.heading("Nombre", text="Nombre")
        self.tree_jug.column("Nombre", width=100, anchor='center')
        self.tree_jug.heading("Res", text="Resistencia")
        self.tree_jug.column("Res", width=70, anchor='center')
        self.tree_jug.heading("Min", text="Min/Partido")
        self.tree_jug.column("Min", width=70, anchor='center')
        self.tree_jug.heading("Pj", text="Prob. Jugar")
        self.tree_jug.column("Pj", width=70, anchor='center')
        self.tree_jug.pack(fill=tk.Y, expand=False)
        self._llenar_lista_jugadores()

        lbl_hist = ttk.Label(frm_left, text="Historial de lesiones (selecciona jugador):")
        lbl_hist.pack(anchor='w', pady=(8,0))
        self.tree_hist = ttk.Treeview(frm_left, columns=("Semana","Fecha","Dias","Lambda"), show='headings', height=8)
        for c, t, w in [("Semana","Semana", 50),("Fecha","Fecha", 80),("Dias","Días Baja", 60),("Lambda","Riesgo", 60)]:
            self.tree_hist.heading(c, text=t)
            self.tree_hist.column(c, width=w, anchor='center')
        self.tree_hist.pack(fill=tk.BOTH, expand=False)

        self.tree_jug.bind("<<TreeviewSelect>>", self._on_jugador_select)

        # Right: resultados y gráficos
        lbl_res = ttk.Label(frm_right, text="Resultados acumulados:")
        lbl_res.pack(anchor='w')
        columns = ('Jugador','Resistencia','Total_Lesiones','Total_Dias_Baja','Min_Jug_(H:M:S)','Días_Entr','Días_Act','Días_Desc')
        self.tree_res = ttk.Treeview(frm_right, columns=columns, show='headings', height=10)
        
        # Definir anchos específicos para reducir espacio
        col_widths = {
            'Jugador': 100,
            'Resistencia': 70,
            'Total_Lesiones': 60,
            'Total_Dias_Baja': 60,
            'Min_Jug_(H:M:S)': 90,
            'Días_Entr': 60,
            'Días_Act': 60,
            'Días_Desc': 60
        }
        
        for col in columns:
            self.tree_res.heading(col, text=col)
            self.tree_res.column(col, width=col_widths.get(col, 80), anchor='center')
        self.tree_res.pack(fill=tk.BOTH, expand=False)

        # Canvas para gráficos
        self.fig = plt.Figure(figsize=(7,4))
        self.ax1 = self.fig.add_subplot(121)
        self.ax2 = self.fig.add_subplot(122)
        self.canvas = FigureCanvasTkAgg(self.fig, master=frm_right)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, pady=8)
        self.canvas.mpl_connect('pick_event', self._on_pick)

        # Label de progreso
        self.lbl_progreso = ttk.Label(frm_right, text="Estado: listo")
        self.lbl_progreso.pack(anchor='w')

        # Almacenamiento de últimos resultados
        self.ult_resultados = None
        self.ult_registros = None

    def _llenar_lista_jugadores(self):
        for i in self.tree_jug.get_children():
            self.tree_jug.delete(i)
        for j in self.jugadores:
            self.tree_jug.insert('', tk.END, values=(j[0], j[1], j[2], j[3]), text=j[0])
        # Nota: usamos text para el nombre (visible al seleccionarlo luego)

    def cargar_excel(self):
        ruta = filedialog.askopenfilename(title="Selecciona archivo Excel", filetypes=[("Excel files","*.xlsx;*.xls")])
        if not ruta:
            return
        try:
            conf, jug = leer_excel_config_y_jugadores(ruta)
            if conf:
                # mezclar conf con defaults
                for k,v in conf.items():
                    self.config[k] = v
            if jug:
                self.jugadores = jug
            else:
                messagebox.showinfo("Aviso", "No se encontraron jugadores válidos en el Excel. Usando perfiles por defecto.")
                self.jugadores = DEFAULT_JUGADORES.copy()
            # actualizar simulador
            self.simulador = Simulador(config=self.config, jugadores=self.jugadores)
            # actualizar lista de jugadores en GUI
            # para Treeview simple, vamos a limpiar y recrear con texto representando nombre
            for it in self.tree_jug.get_children():
                self.tree_jug.delete(it)
            for perfil in self.jugadores:
                nombre = perfil[0]
                self.tree_jug.insert('', tk.END, text=nombre, values=(nombre, perfil[1], perfil[2], perfil[3]))
            messagebox.showinfo("Carga completada", f"Excel cargado correctamente desde:\n{ruta}")
        except Exception as e:
            messagebox.showerror("Error al leer Excel", str(e))

    def abrir_editor_config(self):
        # Ventana simple para editar parámetros clave
        top = tk.Toplevel(self.root)
        top.title("Editar Configuración")
        entries = {}
        row = 0
        for k in ["PARTIDOS_TEMPORADA","FECHA_INICIO","LAMBDA_BASE_MEDIA","PESO_ENTRENAMIENTO","PESO_MINUTOS_JUGADOS","MIN_DIAS_BAJA","MAX_DIAS_BAJA"]:
            ttk.Label(top, text=k).grid(row=row, column=0, sticky='w', padx=4, pady=2)
            val = self.config.get(k, "")
            e = ttk.Entry(top, width=30)
            e.grid(row=row, column=1, padx=4, pady=2)
            e.insert(0, str(val))
            entries[k] = e
            row += 1

        def guardar():
            try:
                for k, ent in entries.items():
                    txt = ent.get().strip()
                    if not txt:
                        continue
                    if k == "FECHA_INICIO":
                        try:
                            self.config[k] = datetime.strptime(txt, "%Y-%m-%d").date()
                        except Exception:
                            self.config[k] = pd.to_datetime(txt).date()
                    elif k in ["PARTIDOS_TEMPORADA","MIN_DIAS_BAJA","MAX_DIAS_BAJA"]:
                        self.config[k] = int(txt)
                    else:
                        self.config[k] = float(txt)
                # recrear simulador con nueva config
                self.simulador = Simulador(config=self.config, jugadores=self.jugadores)
                messagebox.showinfo("Configuración", "Configuración actualizada.")
                top.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar: {e}")

        btn = ttk.Button(top, text="Guardar", command=guardar)
        btn.grid(row=row, column=0, columnspan=2, pady=6)

    def ejecutar_simulacion_gui(self):
        self.lbl_progreso.config(text="Estado: ejecutando simulación...")
        self.root.update_idletasks()
        try:
            resultados, registros = self.simulador.ejecutar_simulacion(progreso_callback=self._progreso_callback)
            self.ult_resultados = resultados
            self.ult_registros = registros
            self._mostrar_resultados_en_tabla(resultados)
            self._dibujar_graficos(resultados)
            self.lbl_progreso.config(text="Estado: simulación completada.")
        except Exception as e:
            messagebox.showerror("Error en simulación", str(e))
            self.lbl_progreso.config(text="Estado: error en simulación")

    def _progreso_callback(self, actual, total, nombre):
        self.lbl_progreso.config(text=f"Simulando {actual}/{total}: {nombre}")
        self.root.update_idletasks()

    def _mostrar_resultados_en_tabla(self, resultados):
        for it in self.tree_res.get_children():
            self.tree_res.delete(it)
        for r in resultados:
            self.tree_res.insert('', tk.END, values=(
                r['Jugador'],
                r['Factor_Resistencia'],
                r['Total_Lesiones'],
                r['Total_Dias_Baja'],
                r['Total_Minutos_Formato'],
                r['Total_Dias_Entrenamiento'],
                r['Total_Dias_Activos'],
                r['Total_Dias_Descanso']
            ))
        # Llenar historial vacio
        for it in self.tree_hist.get_children():
            self.tree_hist.delete(it)

    def _dibujar_graficos(self, resultados):
        # limpiar ejes
        self.ax1.clear()
        self.ax2.clear()

        df = pd.DataFrame(resultados).sort_values(by='Total_Dias_Baja', ascending=False)
        self.current_scatter_df = df  # Guardar para referencia en clics
        if df.empty:
            return

        # Grafico 1: barras Días Baja y linea Minutos
        jugadores = df['Jugador'].tolist()
        dias_baja = df['Total_Dias_Baja'].tolist()
        minutos_int = df['Total_Minutos_Jugados_Int'].tolist()

        self.ax1.bar(jugadores, dias_baja)
        self.ax1.set_xticklabels(jugadores, rotation=45, ha='right', fontsize=8)
        self.ax1.set_title('Días de Baja por Jugador')
        self.ax1.set_ylabel('Total Días Baja')

        # Usar ax2 como scatter/resistencia
        # Habilitar picker=5 (tolerancia de 5 puntos)
        self.ax2.scatter(df['Factor_Resistencia'], df['Total_Dias_Baja'], picker=5)
        self.ax2.set_title('Resistencia vs Días Baja (click para ver)')
        self.ax2.set_xlabel('Factor Resistencia')
        self.ax2.set_ylabel('Días Baja')

        self.fig.tight_layout()
        self.canvas.draw()

    def _on_pick(self, event):
        # Verificar que sea un evento mouse click valido y que tengamos datos
        if not hasattr(self, 'current_scatter_df') or self.current_scatter_df is None:
            return
        
        # event.ind contiene los indices de los puntos bajo el cursor
        if event.ind is not None and len(event.ind) > 0:
            idx = event.ind[0]
            # Obtener fila correspondiente del DF guardado
            # OJO: event.ind es indice del array ploteado, que corresponde al orden del DF
            row = self.current_scatter_df.iloc[idx]
            nombre = row['Jugador']
            resistencia = row['Factor_Resistencia']
            dias = row['Total_Dias_Baja']
            
            messagebox.showinfo("Detalle Jugador", f"Jugador: {nombre}\nResistencia: {resistencia}\nDías Baja: {dias}")

    def _on_jugador_select(self, event):
        sel = self.tree_jug.selection()
        if not sel:
            return
        # obtener nombre del item (text)
        item = sel[0]
        nombre = self.tree_jug.item(item, 'text')
        # limpiar historial
        for it in self.tree_hist.get_children():
            self.tree_hist.delete(it)
        if not self.ult_resultados:
            return
        # buscar historial en ult_registros / ult_resultados
        jugador_res = next((r for r in self.ult_resultados if r['Jugador'] == nombre), None)
        if jugador_res:
            for lesion in jugador_res['Historial_Lesiones']:
                self.tree_hist.insert('', tk.END, values=(lesion['Semana'], lesion['Fecha'], lesion['Dias_Baja'], lesion['Riesgo_Lambda']))

    def exportar_resultados(self):
        if not self.ult_resultados:
            messagebox.showinfo("Sin datos", "No hay resultados para exportar. Ejecuta la simulación primero.")
            return
        carpeta = filedialog.askdirectory(title="Selecciona carpeta para exportar (se crearán archivos)")
        if not carpeta:
            return
        # Exportar a Excel (igual que tu función, pero opcional)
        nombre_archivo_excel = os.path.join(carpeta, "simulacion_resultados_exportadas.xlsx")
        with pd.ExcelWriter(nombre_archivo_excel, engine='openpyxl') as writer:
            df_acum = pd.DataFrame(self.ult_resultados)
            df_acum.to_excel(writer, sheet_name='Resultados_Acumulados', index=False)
            # Historial
            lesiones_flat = []
            for res in self.ult_resultados:
                for lesion in res['Historial_Lesiones']:
                    lesiones_flat.append({
                        'Jugador': res['Jugador'],
                        'Semana': lesion['Semana'],
                        'Fecha_Lesion': lesion['Fecha'],
                        'Dias_Baja': lesion['Dias_Baja'],
                        'Riesgo_Lambda': lesion['Riesgo_Lambda']
                    })
            pd.DataFrame(lesiones_flat).to_excel(writer, sheet_name='Historial_Lesiones', index=False)
        messagebox.showinfo("Exportado", f"Resultados exportados a:\n{nombre_archivo_excel}")

def main():
    root = tk.Tk()
    app = AppGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()