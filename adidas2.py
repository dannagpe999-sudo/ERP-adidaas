"""
ERP Adidas - Sistema de Gestión Empresarial Profesional
Proyecto Final - Taller de Software Empresarial
Julio 2026
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
import random

# ============================================
# CONFIGURACIÓN DE PÁGINA
# ============================================
st.set_page_config(
    page_title="ERP Adidas - Sistema Empresarial",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# ESTILOS CSS PROFESIONALES
# ============================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&display=swap');

    * { font-family: 'Montserrat', sans-serif; }

    .main-header {
        background: linear-gradient(135deg, #000000 0%, #1a1a1a 50%, #0066CC 100%);
        color: white;
        padding: 30px;
        text-align: center;
        font-size: 32px;
        font-weight: 700;
        border-radius: 15px;
        margin-bottom: 25px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
    }

    .kpi-card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s, box-shadow 0.3s;
        border-left: 5px solid #0066CC;
    }

    .kpi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }

    .product-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        text-align: center;
        transition: transform 0.3s;
        cursor: pointer;
    }

    .product-card:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(0,102,204,0.3);
    }

    .stButton > button {
        background: linear-gradient(135deg, #000000, #0066CC);
        color: white;
        border-radius: 10px;
        padding: 12px 30px;
        font-weight: 600;
        font-size: 16px;
        border: none;
        transition: all 0.3s;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(0,102,204,0.4);
    }

    .footer {
        background: linear-gradient(135deg, #000000, #0066CC);
        color: white;
        text-align: center;
        padding: 30px;
        border-radius: 15px;
        margin-top: 40px;
    }

    .section-title {
        font-size: 24px;
        font-weight: 700;
        color: #000;
        border-bottom: 3px solid #0066CC;
        padding-bottom: 10px;
        margin-bottom: 20px;
    }

    .alert-critical {
        background: linear-gradient(135deg, #ff4444, #cc0000);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }

    .alert-warning {
        background: linear-gradient(135deg, #ffaa00, #ff8800);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }

    .production-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        margin: 10px 0;
        border-left: 4px solid #0066CC;
    }

    .supply-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        margin: 10px 0;
        border-left: 4px solid #FF6600;
    }
</style>
""", unsafe_allow_html=True)


# ============================================
# FUNCIÓN PARA IMÁGENES FALLBACK
# ============================================
def get_adidas_image(product_name):
    """Genera URLs de imágenes de Adidas funcionales"""
    image_map = {
        'Ultraboost 23': 'data:image/webp;base64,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',
        'Essentials Tee': 'https://assets.adidas.com/images/h_840,f_auto,q_auto,fl_lossy,c_fill,g_auto/f4d8c4d510ee43e3b345b6085eb89534_9366/Trefoil_Essentials_Tee_Grey_JC9988_21_model.jpg',
        'Tiro 23 Pants': 'https://th.bing.com/th/id/R.2c46dd8c3f8c063ffb81fca57b83b9cc?rik=8nv%2bQtEdQkOvtQ&pid=ImgRaw&r=0',
        'Supernova 2': 'https://tse1.mm.bing.net/th/id/OIP.ANJDeFyd7P-7xhRf5o1rfgHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3',
        'Essentials Hoodie': 'https://assets.adidas.com/images/w_1880,f_auto,q_auto/a8bdb8372fd84f22aa56f4c640686835_9366/JE6338_21_model.jpg',
        'Stan Smith': 'https://tse4.mm.bing.net/th/id/OIP.yOjwedN6PFZL8jSFQY-5oQHaHa?r=0&rs=1&pid=ImgDetMain&o=7&rm=3',
        'Adizero Pro 3': 'https://tse1.mm.bing.net/th/id/OIP.tifk1LPGRe36EnZW4nVlsQHaHa?r=0&w=1000&h=1000&rs=1&pid=ImgDetMain&o=7&rm=3',
        'Firebird Track': 'https://assets.adidas.com/images/w_600,f_auto,q_auto/a3afa4f174284a03bb03af000089875e_9366/Adicolor_Classics_Firebird_Track_Jacket_Burgundy_IB7406_01_laydown.jpg',
        'NMD R1': 'https://assets.adidas.com/images/w_1880,f_auto,q_auto/38e7263475474054b17ead1f00925f6b_9366/H02333_01_standard.jpg',
        '4DFWD 2': 'https://images.stockx.com/images/adidas-4DFWD-2-Black-Lucid-Blue.jpg?fit=fill&bg=FFFFFF&w=700&h=500&fm=webp&auto=compress&q=90&dpr=2&trim=color&updated_at=1713807869'
    }
    return image_map.get(product_name, 'https://via.placeholder.com/200x200?text=Adidas')


# ============================================
# DATOS REALISTAS DE ADIDAS
# ============================================

# Productos con imágenes reales y datos de mercado
if 'productos' not in st.session_state:
    st.session_state.productos = pd.DataFrame({
        'SKU': ['ADI-UB-23', 'ADI-ESS-TEE', 'ADI-TR23-PT', 'ADI-SN-2', 'ADI-ESS-HD',
                'ADI-ST-SM', 'ADI-AZ-PRO', 'ADI-FB-TR', 'ADI-NMD-R1', 'ADI-4DFWD'],
        'Nombre': ['Ultraboost 23', 'Essentials Tee', 'Tiro 23 Pants', 'Supernova 2',
                   'Essentials Hoodie', 'Stan Smith', 'Adizero Pro 3', 'Firebird Track',
                   'NMD R1', '4DFWD 2'],
        'Categoría': ['Calzado', 'Ropa', 'Ropa', 'Calzado', 'Ropa', 'Calzado', 'Calzado', 'Ropa', 'Calzado', 'Calzado'],
        'Precio': [180.00, 35.00, 55.00, 100.00, 65.00, 90.00, 200.00, 85.00, 140.00, 200.00],
        'Costo': [90.00, 12.00, 20.00, 45.00, 25.00, 40.00, 100.00, 35.00, 60.00, 95.00],
        'Stock Total': [2547, 15890, 8765, 12340, 6543, 9876, 2345, 5432, 7654, 3210],
        'Ventas Mes': [450, 2800, 1500, 2100, 980, 1800, 320, 850, 1200, 480],
        'Ventas Año': [5400, 33600, 18000, 25200, 11760, 21600, 3840, 10200, 14400, 5760],
        'Crecimiento': [12.5, 8.3, 15.2, 10.1, 5.7, 18.9, 22.3, 7.8, 14.5, 9.2],
        'Rating': [4.8, 4.5, 4.6, 4.4, 4.7, 4.9, 4.3, 4.5, 4.6, 4.2],
    })

# Tiendas con datos financieros realistas
if 'tiendas' not in st.session_state:
    st.session_state.tiendas = pd.DataFrame({
        'Tienda': ['Antea Querétaro', 'Galerías CDMX', 'Perisur CDMX', 'Santa Fe CDMX',
                   'Guadalajara Centro', 'Monterrey Galerías', 'Puebla Angelópolis', 'León Centro',
                   'Mérida Galerías', 'Cancún La Isla', 'Tijuana Plaza', 'CD Querétaro',
                   'CD Monterrey', 'CD Guadalajara', 'Bodega Central'],
        'Tipo': ['Tienda', 'Tienda', 'Tienda', 'Tienda', 'Tienda', 'Tienda', 'Tienda', 'Tienda',
                 'Tienda', 'Tienda', 'Tienda', 'CD', 'CD', 'CD', 'Bodega'],
        'Ciudad': ['Querétaro', 'CDMX', 'CDMX', 'CDMX', 'Guadalajara', 'Monterrey', 'Puebla', 'León',
                   'Mérida', 'Cancún', 'Tijuana', 'Querétaro', 'Monterrey', 'Guadalajara', 'EdoMex'],
        'Ventas Diarias': [28500, 45000, 38000, 42000, 32000, 35000, 22000, 18000, 25000, 30000, 20000, 0, 0, 0, 0],
        'Ventas Mensuales': [855000, 1350000, 1140000, 1260000, 960000, 1050000, 660000, 540000, 750000, 900000, 600000,
                             0, 0, 0, 0],
        'Empleados': [25, 35, 30, 32, 28, 30, 22, 18, 20, 24, 20, 150, 200, 180, 100],
        'Stock': [500, 800, 650, 700, 600, 750, 400, 350, 420, 480, 380, 25000, 30000, 20000, 50000],
        'lat': [20.6247, 19.4326, 19.2839, 19.3574, 20.6597, 25.6866, 19.0414, 21.1251, 20.9674, 21.1619, 32.5149,
                20.5881, 25.6866, 20.6122, 19.4517],
        'lon': [-100.4018, -99.1332, -99.1843, -99.2637, -103.3496, -100.3161, -98.2063, -101.6860, -89.5926, -86.8515,
                -117.0382, -100.3899, -100.3161, -103.4011, -99.1257]
    })

# Pedidos realistas
if 'pedidos' not in st.session_state:
    st.session_state.pedidos = pd.DataFrame({
        'ID Pedido': [f'PED-{i:04d}' for i in range(1, 51)],
        'Canal': np.random.choice(['App Móvil', 'E-commerce', 'Tienda Física', 'Distribuidor'], 50),
        'Cliente': np.random.choice(['Juan Pérez', 'María García', 'Carlos López', 'Ana Martínez', 'Pedro Sánchez',
                                     'Laura Torres', 'Roberto Díaz', 'Sofía Ruiz', 'Miguel Ángel', 'Carmen Ortiz',
                                     'Diego Vargas', 'Valentina Ríos', 'Andrés Castro', 'Paola Mendoza',
                                     'Ricardo Jiménez',
                                     'Alejandro Ruiz', 'Isabel Flores', 'Fernando Reyes', 'Patricia Gómez',
                                     'Jorge Hernández'], 50),
        'Producto': np.random.choice(['Ultraboost 23', 'Essentials Tee', 'Stan Smith', 'Supernova 2', 'NMD R1',
                                      'Tiro 23 Pants', 'Essentials Hoodie', 'Adizero Pro 3', 'Firebird Track',
                                      '4DFWD 2'], 50),
        'Cantidad': np.random.randint(1, 5, 50),
        'Total': [0] * 50,
        'Estado': np.random.choice(['Entregado', 'En Proceso', 'Enviado', 'Pendiente'], 50),
        'Fecha': [datetime.now() - timedelta(days=random.randint(0, 30)) for _ in range(50)]
    })

    # Calcular totales
    for i, row in st.session_state.pedidos.iterrows():
        producto = st.session_state.productos[st.session_state.productos['Nombre'] == row['Producto']]
        if not producto.empty:
            st.session_state.pedidos.at[i, 'Total'] = producto['Precio'].values[0] * row['Cantidad']

# Datos de producción
if 'produccion' not in st.session_state:
    st.session_state.produccion = pd.DataFrame({
        'Orden': ['OP-001', 'OP-002', 'OP-003', 'OP-004', 'OP-005'],
        'Producto': ['Ultraboost 23', 'Stan Smith', 'NMD R1', 'Supernova 2', 'Adizero Pro 3'],
        'Cantidad': [5000, 3000, 4000, 3500, 2000],
        'Completado': [3200, 1800, 2500, 2000, 800],
        'Estado': ['En Proceso', 'En Proceso', 'Completado', 'En Proceso', 'Pendiente'],
        'Fecha_Inicio': [datetime.now() - timedelta(days=15), datetime.now() - timedelta(days=10),
                         datetime.now() - timedelta(days=20), datetime.now() - timedelta(days=5),
                         datetime.now()],
        'Fecha_Fin_Estimada': [datetime.now() + timedelta(days=5), datetime.now() + timedelta(days=8),
                               datetime.now() - timedelta(days=2), datetime.now() + timedelta(days=12),
                               datetime.now() + timedelta(days=18)]
    })

# Datos de cadena de suministro
if 'suministro' not in st.session_state:
    st.session_state.suministro = pd.DataFrame({
        'Ruta': ['RUTA-01', 'RUTA-02', 'RUTA-03', 'RUTA-04', 'RUTA-05'],
        'Origen': ['CD Querétaro', 'CD Monterrey', 'CD Guadalajara', 'CD Querétaro', 'CD Monterrey'],
        'Destino': ['Antea Querétaro', 'Galerías CDMX', 'Guadalajara Centro', 'Santa Fe CDMX', 'Perisur CDMX'],
        'Producto': ['Ultraboost 23', 'Essentials Tee', 'Stan Smith', 'NMD R1', 'Supernova 2'],
        'Cantidad': [500, 1000, 300, 400, 600],
        'Estado': ['En Tránsito', 'Entregado', 'En Tránsito', 'Pendiente', 'En Tránsito'],
        'Tiempo_Estimado': [12, 18, 14, 22, 16],
        'Tiempo_Actual': np.random.randint(8, 20, 5)
    })

# Datos financieros
if 'finanzas' not in st.session_state:
    meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio']
    st.session_state.finanzas = pd.DataFrame({
        'Mes': meses,
        'Ingresos': np.random.randint(8000000, 14000000, 7),
        'Costos': np.random.randint(3000000, 5000000, 7),
        'Gastos_Operativos': np.random.randint(1000000, 2500000, 7),
        'Inversiones': np.random.randint(500000, 1500000, 7)
    })
    st.session_state.finanzas['Margen'] = (st.session_state.finanzas['Ingresos'] - st.session_state.finanzas[
        'Costos']) / st.session_state.finanzas['Ingresos'] * 100

# ============================================
# BARRA LATERAL CON LOGO
# ============================================
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/2/20/Adidas_Logo.svg", width=180)
st.sidebar.markdown("---")

st.sidebar.info("""
**👥 Equipo de Desarrollo:**
- Angel Dimas Alcantar
- Fátima Daniela Garza Gallegos
- Danna Guadalupe Salinas Torres
- Nohemí Rivera Sandoval

**📅 Julio 2026**
**📚 Taller de Software Empresarial**
**👨‍🏫 Docente: Luis Gutierrez**
""")

st.sidebar.markdown("---")

menu = st.sidebar.radio(
    "📋 **MÓDULOS DEL SISTEMA**",
    ["🏠 Dashboard Ejecutivo",
     "📦 Inventarios y Productos",
     "🛒 Ventas Omnicanal",
     "🏪 Tiendas y Sucursales",
     "🏭 Producción",
     "🚚 Cadena Suministro",
     "💰 Finanzas",
     "🗺️ Mapa de Tiendas",
     "📊 Business Intelligence",
     "⚠️ Alertas y KPIs"]
)

st.sidebar.markdown("---")
st.sidebar.metric("🟢 Sistema", "Online", delta="99.9% uptime")
st.sidebar.metric("⏰ Última Actualización", datetime.now().strftime("%H:%M:%S"))

# ============================================
# CABECERA PRINCIPAL
# ============================================
col1, col2, col3 = st.columns([1, 4, 1])
with col1:
    st.image("https://upload.wikimedia.org/wikipedia/commons/2/20/Adidas_Logo.svg", width=100)
with col2:
    st.markdown('<div class="main-header">🏢 ERP ADIDAS - SISTEMA DE GESTIÓN EMPRESARIAL</div>', unsafe_allow_html=True)
with col3:
    st.image("https://upload.wikimedia.org/wikipedia/commons/2/20/Adidas_Logo.svg", width=100)

# ============================================
# 1. DASHBOARD EJECUTIVO
# ============================================
if menu == "🏠 Dashboard Ejecutivo":
    st.title("📊 Dashboard Ejecutivo - Visión 360°")

    # KPIs Principales
    st.markdown('<p class="section-title">📈 Indicadores Clave de Desempeño</p>', unsafe_allow_html=True)

    col1, col2, col3, col4, col5 = st.columns(5)

    ventas_totales = st.session_state.tiendas['Ventas Mensuales'].sum()
    productos_total = st.session_state.productos['Stock Total'].sum()
    pedidos_count = len(st.session_state.pedidos[st.session_state.pedidos['Estado'] == 'Entregado'])
    valor_pedidos = st.session_state.pedidos['Total'].sum()
    tiendas_count = len(st.session_state.tiendas[st.session_state.tiendas['Tipo'] == 'Tienda'])

    with col1:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.metric("💰 Ventas Mensuales", f"${ventas_totales:,.0f}", delta="+12.5%")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.metric("📦 Stock Total", f"{productos_total:,}", delta="+5.2%")
        st.markdown('</div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.metric("🛒 Pedidos Entregados", pedidos_count, delta="+8")
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.metric("💵 Valor Pedidos", f"${valor_pedidos:,.0f}", delta="+18.3%")
        st.markdown('</div>', unsafe_allow_html=True)

    with col5:
        st.markdown('<div class="kpi-card">', unsafe_allow_html=True)
        st.metric("🏪 Tiendas", tiendas_count, delta="+2")
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")

    # Gráficos principales
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Ventas por Tienda (Mensual)")
        tiendas_ventas = st.session_state.tiendas[st.session_state.tiendas['Tipo'] == 'Tienda'].nlargest(10,
                                                                                                         'Ventas Mensuales')
        fig1 = px.bar(tiendas_ventas, x='Tienda', y='Ventas Mensuales',
                      color='Ventas Mensuales', text='Ventas Mensuales',
                      title="Top 10 Tiendas por Ventas Mensuales",
                      color_continuous_scale='Blues')
        fig1.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        fig1.update_layout(height=450, xaxis_tickangle=-45)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("🛒 Ventas por Canal")
        ventas_canal = st.session_state.pedidos.groupby('Canal').agg(
            {'Total': 'sum', 'ID Pedido': 'count'}).reset_index()
        fig2 = px.pie(ventas_canal, values='Total', names='Canal',
                      title="Distribución de Ventas por Canal",
                      color_discrete_sequence=['#0066CC', '#000000', '#FF6600', '#00C851'])
        fig2.update_traces(textposition='inside', textinfo='percent+label')
        fig2.update_layout(height=450)
        st.plotly_chart(fig2, use_container_width=True)

    # Productos más vendidos
    st.markdown("---")
    st.subheader("🏆 Top Productos Más Vendidos")

    productos_top = st.session_state.productos.nlargest(6, 'Ventas Mes')

    cols = st.columns(6)
    for i, (_, prod) in enumerate(productos_top.iterrows()):
        with cols[i]:
            st.markdown('<div class="product-card">', unsafe_allow_html=True)
            st.image(get_adidas_image(prod['Nombre']), width=120)
            st.markdown(f"**{prod['Nombre']}**")
            st.markdown(f"⭐ {prod['Rating']}/5.0")
            st.markdown(f"💰 ${prod['Precio']:,.2f}")
            st.markdown(f"📦 Ventas: {prod['Ventas Mes']:,}")
            st.markdown(f"📈 +{prod['Crecimiento']}%")
            st.markdown('</div>', unsafe_allow_html=True)

# ============================================
# 2. INVENTARIOS Y PRODUCTOS
# ============================================
elif menu == "📦 Inventarios y Productos":
    st.title("📦 Gestión de Inventarios y Productos")

    # Catálogo de productos con imágenes
    st.markdown('<p class="section-title">🛍️ Catálogo de Productos</p>', unsafe_allow_html=True)

    # Grid de productos
    for i in range(0, len(st.session_state.productos), 4):
        cols = st.columns(4)
        for j in range(4):
            if i + j < len(st.session_state.productos):
                prod = st.session_state.productos.iloc[i + j]
                with cols[j]:
                    st.markdown('<div class="product-card">', unsafe_allow_html=True)
                    st.image(get_adidas_image(prod['Nombre']), width=150)
                    st.markdown(f"### {prod['Nombre']}")
                    st.markdown(f"**SKU:** {prod['SKU']}")
                    st.markdown(f"**Categoría:** {prod['Categoría']}")
                    st.markdown(f"**Precio:** ${prod['Precio']:,.2f}")
                    st.markdown(f"**Costo:** ${prod['Costo']:,.2f}")
                    st.markdown(
                        f"**Margen:** ${prod['Precio'] - prod['Costo']:,.2f} ({(prod['Precio'] - prod['Costo']) / prod['Precio'] * 100:.1f}%)")
                    st.markdown(f"**Stock:** {prod['Stock Total']:,}")
                    st.markdown(f"**Ventas Mes:** {prod['Ventas Mes']:,}")
                    st.markdown(f"⭐ {prod['Rating']}/5.0")
                    st.markdown('</div>', unsafe_allow_html=True)
                st.markdown("---")

    # Análisis de inventario
    st.markdown("---")
    st.markdown('<p class="section-title">📊 Análisis de Inventario</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        fig1 = px.treemap(st.session_state.productos, path=['Categoría', 'Nombre'],
                          values='Stock Total', color='Stock Total',
                          title="Distribución de Inventario por Categoría",
                          color_continuous_scale='Blues')
        fig1.update_layout(height=500)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.bar(st.session_state.productos, x='Nombre', y=['Ventas Mes', 'Ventas Año'],
                      title="Ventas Mensuales vs Anuales", barmode='group',
                      color_discrete_map={'Ventas Mes': '#0066CC', 'Ventas Año': '#000000'})
        fig2.update_layout(height=500, xaxis_tickangle=-45)
        st.plotly_chart(fig2, use_container_width=True)

# ============================================
# 3. VENTAS OMNICANAL
# ============================================
elif menu == "🛒 Ventas Omnicanal":
    st.title("🛒 Ventas Omnicanal - Todos los Canales")

    # Métricas de ventas
    ventas_hoy = st.session_state.pedidos['Total'].sum()
    pedidos_hoy = len(st.session_state.pedidos)
    ticket_promedio = ventas_hoy / pedidos_hoy if pedidos_hoy > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("💰 Ventas Totales", f"${ventas_hoy:,.2f}", delta="+15.2%")
    col2.metric("🛒 Pedidos", pedidos_hoy, delta="+8")
    col3.metric("💳 Ticket Promedio", f"${ticket_promedio:,.2f}", delta="+5.1%")
    col4.metric("📱 App Móvil", "45%", delta="+3.2%")

    st.markdown("---")

    # Ventas por canal y producto
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Ventas por Canal")
        ventas_trimestre = pd.DataFrame({
            'Canal': ['App Móvil', 'E-commerce', 'Tienda Física', 'Distribuidor'],
            'Julio': [320000, 280000, 450000, 150000],
            'Agosto': [350000, 300000, 480000, 160000],
            'Septiembre': [380000, 320000, 510000, 170000]
        })

        fig1 = go.Figure(data=[
            go.Bar(name='Julio', x=ventas_trimestre['Canal'], y=ventas_trimestre['Julio'], marker_color='#0066CC'),
            go.Bar(name='Agosto', x=ventas_trimestre['Canal'], y=ventas_trimestre['Agosto'], marker_color='#000000'),
            go.Bar(name='Septiembre', x=ventas_trimestre['Canal'], y=ventas_trimestre['Septiembre'],
                   marker_color='#FF6600')
        ])
        fig1.update_layout(title="Ventas Trimestrales por Canal", barmode='group', height=400)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("🏆 Top Productos por Canal")
        top_productos = st.session_state.pedidos.groupby(['Canal', 'Producto']).agg(
            {'Cantidad': 'sum', 'Total': 'sum'}).reset_index().head(10)
        st.dataframe(top_productos, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("📋 Pedidos Recientes")
    st.dataframe(st.session_state.pedidos.sort_values('Fecha', ascending=False).head(10),
                 use_container_width=True, hide_index=True)

# ============================================
# 4. TIENDAS Y SUCURSALES
# ============================================
elif menu == "🏪 Tiendas y Sucursales":
    st.title("🏪 Tiendas y Sucursales - Rendimiento")

    # KPIs de tiendas
    total_tiendas = len(st.session_state.tiendas[st.session_state.tiendas['Tipo'] == 'Tienda'])
    ventas_totales_tiendas = st.session_state.tiendas['Ventas Mensuales'].sum()
    empleados_totales = st.session_state.tiendas['Empleados'].sum()
    venta_promedio = ventas_totales_tiendas / total_tiendas if total_tiendas > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🏪 Tiendas", total_tiendas)
    col2.metric("💰 Ventas Totales", f"${ventas_totales_tiendas:,.0f}")
    col3.metric("👥 Empleados", f"{empleados_totales:,}")
    col4.metric("📊 Venta Promedio", f"${venta_promedio:,.0f}")

    st.markdown("---")

    # Ranking de tiendas
    st.subheader("🏆 Ranking de Tiendas por Ventas")

    tiendas_rank = st.session_state.tiendas[st.session_state.tiendas['Tipo'] == 'Tienda'].sort_values(
        'Ventas Mensuales', ascending=False)

    cols = st.columns(3)
    for i, (_, tienda) in enumerate(tiendas_rank.head(9).iterrows()):
        with cols[i % 3]:
            st.markdown(
                f"### {'🥇' if i == 0 else '🥈' if i == 1 else '🥉' if i == 2 else f'#{i + 1}'} {tienda['Tienda']}")
            st.markdown(f"📍 {tienda['Ciudad']}")
            st.markdown(f"💰 Ventas: ${tienda['Ventas Mensuales']:,.0f}/mes")
            st.markdown(f"👥 Empleados: {tienda['Empleados']}")
            st.markdown(f"📦 Stock: {tienda['Stock']:,}")
            st.progress(tienda['Ventas Mensuales'] / tiendas_rank['Ventas Mensuales'].max())
            st.markdown("---")

# ============================================
# 5. PRODUCCIÓN - MÓDULO INTERACTIVO
# ============================================
elif menu == "🏭 Producción":
    st.title("🏭 Módulo de Producción - Control y Seguimiento")

    # KPIs de producción
    total_ordenes = len(st.session_state.produccion)
    en_proceso = len(st.session_state.produccion[st.session_state.produccion['Estado'] == 'En Proceso'])
    completadas = len(st.session_state.produccion[st.session_state.produccion['Estado'] == 'Completado'])
    pendientes = len(st.session_state.produccion[st.session_state.produccion['Estado'] == 'Pendiente'])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📋 Total Órdenes", total_ordenes)
    col2.metric("⚙️ En Proceso", en_proceso, delta="+2")
    col3.metric("✅ Completadas", completadas)
    col4.metric("⏳ Pendientes", pendientes)

    st.markdown("---")

    # Tabla de órdenes de producción
    st.subheader("📋 Órdenes de Producción")

    # Filtros
    col1, col2 = st.columns(2)
    with col1:
        estado_filtro = st.multiselect("Estado:", st.session_state.produccion['Estado'].unique(),
                                       default=st.session_state.produccion['Estado'].unique())
    with col2:
        producto_filtro = st.multiselect("Producto:", st.session_state.produccion['Producto'].unique(),
                                         default=st.session_state.produccion['Producto'].unique())

    prod_filtrada = st.session_state.produccion[
        (st.session_state.produccion['Estado'].isin(estado_filtro)) &
        (st.session_state.produccion['Producto'].isin(producto_filtro))
        ]

    # Mostrar órdenes
    for _, orden in prod_filtrada.iterrows():
        with st.container():
            st.markdown('<div class="production-card">', unsafe_allow_html=True)
            col1, col2, col3, col4 = st.columns([2, 2, 2, 3])

            with col1:
                st.markdown(f"**📌 {orden['Orden']}**")
                st.markdown(f"**Producto:** {orden['Producto']}")

            with col2:
                st.markdown(f"**Cantidad Total:** {orden['Cantidad']:,}")
                st.markdown(f"**Completado:** {orden['Completado']:,}")
                porcentaje = (orden['Completado'] / orden['Cantidad']) * 100
                st.progress(porcentaje / 100)
                st.markdown(f"**Progreso:** {porcentaje:.1f}%")

            with col3:
                st.markdown(f"**Estado:** {orden['Estado']}")
                st.markdown(f"**Inicio:** {orden['Fecha_Inicio'].strftime('%d/%m/%Y')}")
                st.markdown(f"**Fin Estimado:** {orden['Fecha_Fin_Estimada'].strftime('%d/%m/%Y')}")

            with col4:
                if orden['Estado'] == 'Pendiente':
                    if st.button(f"Iniciar {orden['Orden']}", key=f"start_{orden['Orden']}"):
                        st.success(f"✅ Orden {orden['Orden']} iniciada")
                elif orden['Estado'] == 'En Proceso':
                    if st.button(f"Completar {orden['Orden']}", key=f"complete_{orden['Orden']}"):
                        st.success(f"🎉 Orden {orden['Orden']} completada")
                elif orden['Estado'] == 'Completado':
                    st.success("✅ Completado")

            st.markdown('</div>', unsafe_allow_html=True)

    # Gráficos de producción
    st.markdown("---")
    st.subheader("📊 Análisis de Producción")

    col1, col2 = st.columns(2)

    with col1:
        fig1 = px.bar(st.session_state.produccion, x='Producto', y='Cantidad',
                      color='Estado', title="Cantidad Producida por Producto",
                      color_discrete_map={'Completado': '#00C851', 'En Proceso': '#0066CC', 'Pendiente': '#FF6600'})
        fig1.update_layout(height=400)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = go.Figure()
        for _, orden in st.session_state.produccion.iterrows():
            fig2.add_trace(go.Bar(
                name=orden['Producto'],
                x=['Completado', 'Pendiente'],
                y=[orden['Completado'], orden['Cantidad'] - orden['Completado']],
                text=[orden['Completado'], orden['Cantidad'] - orden['Completado']],
                textposition='inside'
            ))
        fig2.update_layout(title="Estado de Producción por Producto", barmode='stack', height=400)
        st.plotly_chart(fig2, use_container_width=True)

    # Acciones rápidas
    st.markdown("---")
    st.subheader("⚡ Acciones Rápidas")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📋 Nueva Orden de Producción"):
            st.info("Formulario de nueva orden de producción")

    with col2:
        if st.button("📊 Reporte de Producción"):
            st.info("Generando reporte de producción...")

    with col3:
        if st.button("🔍 Verificar Capacidad"):
            st.info("Verificando capacidad de producción...")

# ============================================
# 6. CADENA DE SUMINISTRO - MÓDULO INTERACTIVO
# ============================================
elif menu == "🚚 Cadena Suministro":
    st.title("🚚 Cadena de Suministro - Logística y Distribución")

    # KPIs de suministro
    total_rutas = len(st.session_state.suministro)
    en_transito = len(st.session_state.suministro[st.session_state.suministro['Estado'] == 'En Tránsito'])
    entregadas = len(st.session_state.suministro[st.session_state.suministro['Estado'] == 'Entregado'])
    pendientes = len(st.session_state.suministro[st.session_state.suministro['Estado'] == 'Pendiente'])

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🚛 Rutas Activas", total_rutas)
    col2.metric("🚚 En Tránsito", en_transito)
    col3.metric("✅ Entregas Completadas", entregadas)
    col4.metric("⏳ Pendientes", pendientes)

    st.markdown("---")

    # Tabla de rutas
    st.subheader("🗺️ Rutas de Distribución")

    # Filtros
    col1, col2 = st.columns(2)
    with col1:
        estado_filtro = st.multiselect("Estado:", st.session_state.suministro['Estado'].unique(),
                                       default=st.session_state.suministro['Estado'].unique())
    with col2:
        origen_filtro = st.multiselect("Origen:", st.session_state.suministro['Origen'].unique(),
                                       default=st.session_state.suministro['Origen'].unique())

    sumin_filtrada = st.session_state.suministro[
        (st.session_state.suministro['Estado'].isin(estado_filtro)) &
        (st.session_state.suministro['Origen'].isin(origen_filtro))
        ]

    # Mostrar rutas
    for _, ruta in sumin_filtrada.iterrows():
        with st.container():
            st.markdown('<div class="supply-card">', unsafe_allow_html=True)
            col1, col2, col3, col4 = st.columns([2, 2, 2, 3])

            with col1:
                st.markdown(f"**📍 {ruta['Ruta']}**")
                st.markdown(f"**Origen:** {ruta['Origen']}")
                st.markdown(f"**Destino:** {ruta['Destino']}")

            with col2:
                st.markdown(f"**Producto:** {ruta['Producto']}")
                st.markdown(f"**Cantidad:** {ruta['Cantidad']:,}")
                st.markdown(f"**Estado:** {ruta['Estado']}")

            with col3:
                st.markdown(f"**Tiempo Estimado:** {ruta['Tiempo_Estimado']} hrs")
                st.markdown(f"**Tiempo Actual:** {ruta['Tiempo_Actual']} hrs")
                progreso = (ruta['Tiempo_Actual'] / ruta['Tiempo_Estimado']) * 100
                st.progress(min(progreso, 100) / 100)
                if ruta['Estado'] == 'En Tránsito':
                    st.markdown(f"**Progreso:** {min(progreso, 100):.0f}%")

            with col4:
                if ruta['Estado'] == 'Pendiente':
                    if st.button(f"Iniciar {ruta['Ruta']}", key=f"start_supply_{ruta['Ruta']}"):
                        st.success(f"🚚 Ruta {ruta['Ruta']} iniciada")
                elif ruta['Estado'] == 'En Tránsito':
                    if st.button(f"Entregar {ruta['Ruta']}", key=f"deliver_{ruta['Ruta']}"):
                        st.success(f"✅ Ruta {ruta['Ruta']} entregada")
                elif ruta['Estado'] == 'Entregado':
                    st.success("✅ Entregado")

            st.markdown('</div>', unsafe_allow_html=True)

    # Gráficos de suministro
    st.markdown("---")
    st.subheader("📊 Análisis de Cadena de Suministro")

    col1, col2 = st.columns(2)

    with col1:
        fig1 = px.bar(st.session_state.suministro, x='Origen', y='Cantidad',
                      color='Estado', title="Cantidad de Productos por Origen",
                      color_discrete_map={'Entregado': '#00C851', 'En Tránsito': '#0066CC', 'Pendiente': '#FF6600'})
        fig1.update_layout(height=400)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.bar(st.session_state.suministro, x='Destino', y='Cantidad',
                      color='Producto', title="Distribución por Destino",
                      color_discrete_sequence=px.colors.qualitative.Set2)
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)

    # Acciones rápidas
    st.markdown("---")
    st.subheader("⚡ Acciones Rápidas")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🚚 Nueva Ruta de Distribución"):
            st.info("Formulario de nueva ruta de distribución")

    with col2:
        if st.button("📊 Reporte de Logística"):
            st.info("Generando reporte logístico...")

    with col3:
        if st.button("📍 Optimizar Rutas"):
            st.info("Optimizando rutas de distribución...")

# ============================================
# 7. FINANZAS - MÓDULO INTERACTIVO
# ============================================
elif menu == "💰 Finanzas":
    st.title("💰 Finanzas - Gestión Financiera")

    # KPIs financieros
    ingresos_totales = st.session_state.finanzas['Ingresos'].sum()
    costos_totales = st.session_state.finanzas['Costos'].sum()
    gastos_totales = st.session_state.finanzas['Gastos_Operativos'].sum()
    margen_promedio = st.session_state.finanzas['Margen'].mean()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("💰 Ingresos Totales", f"${ingresos_totales:,.0f}", delta="+12.3%")
    col2.metric("💸 Costos Totales", f"${costos_totales:,.0f}", delta="+8.1%")
    col3.metric("📊 Gastos Operativos", f"${gastos_totales:,.0f}", delta="+5.7%")
    col4.metric("📈 Margen Promedio", f"{margen_promedio:.1f}%", delta="+2.4%")

    st.markdown("---")

    # Gráficos financieros
    st.subheader("📊 Análisis Financiero")

    col1, col2 = st.columns(2)

    with col1:
        fig1 = go.Figure()
        fig1.add_trace(go.Scatter(x=st.session_state.finanzas['Mes'], y=st.session_state.finanzas['Ingresos'],
                                  mode='lines+markers', name='Ingresos', line=dict(color='#0066CC', width=3)))
        fig1.add_trace(go.Scatter(x=st.session_state.finanzas['Mes'], y=st.session_state.finanzas['Costos'],
                                  mode='lines+markers', name='Costos', line=dict(color='#FF6600', width=3)))
        fig1.add_trace(go.Scatter(x=st.session_state.finanzas['Mes'], y=st.session_state.finanzas['Gastos_Operativos'],
                                  mode='lines+markers', name='Gastos Operativos', line=dict(color='#000000', width=3)))
        fig1.update_layout(title="Evolución Financiera 2026", xaxis_title="Mes", yaxis_title="Monto ($)",
                           height=450, hovermode='x unified')
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = px.bar(st.session_state.finanzas, x='Mes', y='Margen',
                      color='Margen', title="Margen de Ganancia por Mes",
                      color_continuous_scale=['#FF4444', '#FFAA00', '#00C851'])
        fig2.update_traces(texttemplate='%{y:.1f}%', textposition='outside')
        fig2.update_layout(height=450)
        st.plotly_chart(fig2, use_container_width=True)

    # Tabla financiera
    st.markdown("---")
    st.subheader("📋 Detalle Financiero")

    col1, col2 = st.columns(2)

    with col1:
        st.dataframe(st.session_state.finanzas, use_container_width=True, hide_index=True)

    with col2:
        st.subheader("📊 Resumen por Trimestre")
        trimestres = {
            'Q1': st.session_state.finanzas.iloc[0:3]['Ingresos'].sum(),
            'Q2': st.session_state.finanzas.iloc[3:6]['Ingresos'].sum(),
            'Q3': st.session_state.finanzas.iloc[6:7]['Ingresos'].sum()
        }
        fig3 = px.pie(values=list(trimestres.values()), names=list(trimestres.keys()),
                      title="Distribución de Ingresos por Trimestre",
                      color_discrete_sequence=['#0066CC', '#000000', '#FF6600'])
        st.plotly_chart(fig3, use_container_width=True)

    # Acciones rápidas
    st.markdown("---")
    st.subheader("⚡ Acciones Rápidas")

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("📊 Generar Reporte Financiero"):
            st.info("Generando reporte financiero...")

    with col2:
        if st.button("💵 Proyección de Ventas"):
            st.info("Calculando proyección de ventas...")

    with col3:
        if st.button("📈 Análisis de ROI"):
            st.info("Analizando ROI...")

# ============================================
# 8. MAPA DE TIENDAS INTERACTIVO
# ============================================
elif menu == "🗺️ Mapa de Tiendas":
    st.title("🗺️ Red de Tiendas y Distribución - México")

    # Filtros
    col1, col2, col3 = st.columns(3)
    with col1:
        tipo_filtro = st.multiselect("Tipo:", st.session_state.tiendas['Tipo'].unique(),
                                     default=st.session_state.tiendas['Tipo'].unique())
    with col2:
        ventas_min = st.slider("Ventas Mínimas ($)", 0, 1500000, 0)
    with col3:
        stock_min = st.slider("Stock Mínimo", 0, 60000, 0)

    tiendas_filtradas = st.session_state.tiendas[
        (st.session_state.tiendas['Tipo'].isin(tipo_filtro)) &
        (st.session_state.tiendas['Ventas Mensuales'] >= ventas_min) &
        (st.session_state.tiendas['Stock'] >= stock_min)
        ]

    fig = px.scatter_mapbox(
        tiendas_filtradas, lat='lat', lon='lon',
        hover_name='Tienda',
        hover_data={'Tipo': True, 'Ventas Mensuales': True, 'Empleados': True, 'Stock': True,
                    'lat': False, 'lon': False},
        color='Tipo', size='Ventas Mensuales', size_max=40,
        zoom=4.5, center={'lat': 23.5, 'lon': -102.0},
        title='Red de Tiendas y Centros de Distribución Adidas',
        color_discrete_map={'Tienda': '#000000', 'CD': '#0066CC', 'Bodega': '#FF6600'}
    )
    fig.update_layout(mapbox_style="carto-positron", height=650)
    st.plotly_chart(fig, use_container_width=True)

    # Info detallada al hacer clic
    st.markdown("---")
    st.subheader("📋 Detalle de Ubicaciones")
    st.dataframe(tiendas_filtradas[['Tienda', 'Tipo', 'Ciudad', 'Ventas Mensuales', 'Empleados', 'Stock']],
                 use_container_width=True, hide_index=True)

# ============================================
# 9. BUSINESS INTELLIGENCE
# ============================================
elif menu == "📊 Business Intelligence":
    st.title("📊 Business Intelligence - Análisis Avanzado")

    # KPIs avanzados
    col1, col2, col3, col4 = st.columns(4)

    margen_promedio = ((st.session_state.productos['Precio'] - st.session_state.productos['Costo']) /
                       st.session_state.productos['Precio'] * 100).mean()
    crecimiento_promedio = st.session_state.productos['Crecimiento'].mean()
    ventas_por_empleado = st.session_state.tiendas['Ventas Mensuales'].sum() / st.session_state.tiendas[
        'Empleados'].sum()
    rotacion = st.session_state.productos['Ventas Mes'].sum() / st.session_state.productos['Stock Total'].sum() * 100

    col1.metric("📈 Margen Promedio", f"{margen_promedio:.1f}%", delta="+2.1%")
    col2.metric("🚀 Crecimiento", f"{crecimiento_promedio:.1f}%", delta="+1.5%")
    col3.metric("👥 Ventas/Empleado", f"${ventas_por_empleado:,.0f}", delta="+8.2%")
    col4.metric("🔄 Rotación Stock", f"{rotacion:.1f}%", delta="+3.4%")

    st.markdown("---")

    # Análisis de correlación
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Correlación Precio vs Ventas")
        fig1 = px.scatter(st.session_state.productos, x='Precio', y='Ventas Mes',
                          size='Stock Total', color='Categoría', hover_name='Nombre',
                          title="Relación Precio-Ventas",
                          color_discrete_map={'Calzado': '#0066CC', 'Ropa': '#000000'})
        fig1.update_layout(height=400)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        st.subheader("📈 Tendencia de Crecimiento por Categoría")
        crecimiento_cat = st.session_state.productos.groupby('Categoría')['Crecimiento'].mean().reset_index()
        fig2 = px.bar(crecimiento_cat, x='Categoría', y='Crecimiento',
                      title="Crecimiento Promedio por Categoría (%)",
                      color='Categoría', text='Crecimiento',
                      color_discrete_map={'Calzado': '#0066CC', 'Ropa': '#000000'})
        fig2.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)

    # Matriz de correlación
    st.markdown("---")
    st.subheader("📊 Matriz de Correlación de Variables")
    corr_matrix = st.session_state.productos[['Precio', 'Stock Total', 'Ventas Mes', 'Rating']].corr()
    fig3 = px.imshow(corr_matrix, text_auto=True, title="Matriz de Correlación",
                     color_continuous_scale='RdBu_r')
    st.plotly_chart(fig3, use_container_width=True)

# ============================================
# 10. ALERTAS Y KPIS
# ============================================
elif menu == "⚠️ Alertas y KPIs":
    st.title("⚠️ Sistema de Alertas y Monitoreo KPIs")

    # Alertas críticas
    st.markdown('<p class="section-title">🔴 Alertas Críticas</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            '<div class="alert-critical">🚨 <b>URGENTE:</b> Stock bajo de Ultraboost 23 (30 unidades en Tienda Antea)<br>📅 Acción requerida: Reabastecimiento inmediato</div>',
            unsafe_allow_html=True)
        st.markdown(
            '<div class="alert-critical">🔴 <b>PEDIDO EN RIESGO:</b> PED-012 con retraso de 2 días<br>📞 Contactar a cliente: María García</div>',
            unsafe_allow_html=True)

    with col2:
        st.markdown(
            '<div class="alert-warning">🟡 <b>ATENCIÓN:</b> Proveedor Global Sports con retraso de 5 días<br>🏭 Impacto: OP-003 Stan Smith</div>',
            unsafe_allow_html=True)
        st.markdown(
            '<div class="alert-warning">🟡 <b>CAPACIDAD:</b> Bodega Central al 85%<br>📦 Recomendación: Redistribuir inventario</div>',
            unsafe_allow_html=True)

    st.markdown("---")

    # Panel de KPIs en tiempo real
    st.markdown('<p class="section-title">📊 Panel de KPIs en Tiempo Real</p>', unsafe_allow_html=True)

    # Velocímetros de KPIs
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        fig1 = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=96.5,
            delta={'reference': 95, 'increasing': {'color': "#00C851"}},
            title={'text': "Entregas a Tiempo (%)"},
            gauge={'axis': {'range': [None, 100]}, 'bar': {'color': "#0066CC"},
                   'steps': [{'range': [0, 80], 'color': "#ffdddd"},
                             {'range': [80, 95], 'color': "#ffffcc"},
                             {'range': [95, 100], 'color': "#ddffdd"}]}
        ))
        fig1.update_layout(height=250)
        st.plotly_chart(fig1, use_container_width=True)

    with col2:
        fig2 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=4.8,
            title={'text': "Satisfacción Cliente (/5)"},
            gauge={'axis': {'range': [None, 5]}, 'bar': {'color': "#000000"},
                   'steps': [{'range': [0, 3], 'color': "#ffdddd"},
                             {'range': [3, 4], 'color': "#ffffcc"},
                             {'range': [4, 5], 'color': "#ddffdd"}]}
        ))
        fig2.update_layout(height=250)
        st.plotly_chart(fig2, use_container_width=True)

    with col3:
        fig3 = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=66.2,
            delta={'reference': 60, 'increasing': {'color': "#00C851"}},
            title={'text': "Margen Bruto (%)"},
            gauge={'axis': {'range': [None, 100]}, 'bar': {'color': "#FF6600"}}
        ))
        fig3.update_layout(height=250)
        st.plotly_chart(fig3, use_container_width=True)

    with col4:
        fig4 = go.Figure(go.Indicator(
            mode="gauge+number",
            value=245,
            title={'text': "ROI (%)"},
            gauge={'axis': {'range': [None, 300]}, 'bar': {'color': "#00C851"}}
        ))
        fig4.update_layout(height=250)
        st.plotly_chart(fig4, use_container_width=True)

    # Alertas personalizadas
    st.markdown("---")
    st.subheader("🔔 Configurar Alertas")

    col1, col2 = st.columns(2)
    with col1:
        alert_type = st.selectbox("Tipo de Alerta:", ["Stock Bajo", "Pedido Retrasado", "Producción Atrasada"])
        threshold = st.number_input("Umbral:", min_value=0, value=100)
        if st.button("Agregar Alerta"):
            st.success(f"✅ Alerta configurada: {alert_type} - Umbral: {threshold}")

    with col2:
        st.markdown("**Alertas Configuradas:**")
        alertas = [
            "🔴 Stock bajo: Ultraboost 23 (Umbral: 500)",
            "🟡 Producción: OP-004 retrasada 2 días",
            "🟢 Proveedor: Global Sports - OK"
        ]
        for alerta in alertas:
            st.markdown(f"- {alerta}")

# ============================================
# PIE DE PÁGINA
# ============================================
st.markdown("---")
st.markdown("""
<div class="footer">
    <h2>🏢 ERP Adidas - Sistema de Gestión Empresarial</h2>
    <p><strong>Proyecto Final - Taller de Software Empresarial</strong></p>
    <p>📅 Julio 2026 | 👨‍🏫 Docente: Luis Gutierrez</p>
    <br>
    <p><strong>👥 Equipo de Desarrollo:</strong></p>
    <p>Angel Dimas Alcantar | Fátima Daniela Garza Gallegos</p>
    <p>Danna Guadalupe Salinas Torres | Nohemí Rivera Sandoval</p>
    <br>
    <p style="font-size: 12px;">Tecnología: Python + Streamlit + Plotly | Módulos: ERP Completo</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.success("✅ ERP funcionando - Todos los módulos activos")
