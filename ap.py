import streamlit as st

st.set_page_config(page_title="Process Automation Analyzer", layout="centered")

st.title("🚀 Process Automation Analyzer")
st.markdown("Detecta qué procesos deberías automatizar en tu empresa")

HOURLY_COST = 15

# Estado
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# INPUT
st.subheader("➕ Añadir tarea")

task_name = st.text_input("Nombre de la tarea")
frequency = st.number_input("Veces al día", min_value=1, value=1)
minutes = st.number_input("Minutos por tarea", min_value=1, value=1)

if st.button("Añadir tarea"):
    if task_name:
        st.session_state.tasks.append({
            "task": task_name,
            "frequency": frequency,
            "minutes": minutes
        })

# LISTADO
st.subheader("📋 Tareas añadidas")

if st.session_state.tasks:
    for t in st.session_state.tasks:
        st.write(f"- {t['task']} ({t['frequency']}x/día, {t['minutes']} min)")
else:
    st.info("No hay tareas aún")

# LÓGICA
def analyze(task):
    time_wasted = task["frequency"] * task["minutes"]
    automatable = time_wasted >= 15
    cost = (time_wasted / 60) * HOURLY_COST

    if time_wasted >= 60:
        priority = "🔥 ALTA"
    elif time_wasted >= 30:
        priority = "⚠️ MEDIA"
    else:
        priority = "🟢 BAJA"

    return time_wasted, automatable, cost, priority

# RESULTADOS
if st.button("📊 Analizar procesos"):
    if not st.session_state.tasks:
        st.warning("Añade al menos una tarea")
    else:
        st.subheader("📊 Resultados")

        for t in st.session_state.tasks:
            time_wasted, automatable, cost, priority = analyze(t)

            st.markdown(f"### {t['task']}")
            st.write(f"⏱ Tiempo perdido: {time_wasted} min/día")
            st.write(f"💸 Coste estimado: {round(cost,2)} €/día")
            st.write(f"🤖 Automatizable: {'Sí' if automatable else 'No'}")
            st.write(f"📈 Prioridad: {priority}")
            st.markdown("---")