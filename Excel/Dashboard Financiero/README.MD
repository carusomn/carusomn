# 📊 Dashboard de Análisis de Riesgo Financiero

Un modelo completo de análisis de riesgo para portafolios de inversión, construido en Excel con fórmulas dinámicas y un dashboard interactivo.

![Excel](https://img.shields.io/badge/Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)
![Finance](https://img.shields.io/badge/Finance-Risk%20Analysis-blue?style=for-the-badge)

## 📋 Descripción

Este proyecto proporciona un framework completo para analizar el riesgo y rendimiento de activos financieros. Incluye:

- **4 activos analizados**: AAPL (Apple), BTC (Bitcoin), MSFT (Microsoft), SPY (S&P 500 ETF)
- **10 años de datos históricos**: Mayo 2016 - Mayo 2026
- **Métricas de riesgo institucionales**: Volatilidad, Sharpe Ratio, VaR, Beta, Maximum Drawdown
- **Dashboard interactivo**: Selector de activos con gráficos dinámicos

## 🏗️ Arquitectura del Modelo

| Hoja | Descripción |
|------|-------------|
| `Dashboard` | Dashboard final con visualizaciones |
| `01_Data_Raw` | Datos descargados (Power Query) |
| `02_Data_Clean` | Precios limpios en formato tabla |
| `03_Returns` | Retornos diarios, acumulados y drawdowns |
| `04_Risk_Metrics` | Todas las métricas de riesgo calculadas |
 

## 📈 Métricas Calculadas

### Métricas de Rendimiento
- **Rendimiento Diario**: Retorno logarítmico diario
- **Rendimiento Acumulado**: Producto compuesto de retornos (1+r₁)×(1+r₂)×...
- **Rendimiento Anualizado**: Promedio diario × 252 días de trading

### Métricas de Riesgo

| Métrica | Fórmula | Descripción |
|---------|---------|-------------|
| **Volatilidad Diaria** | `STDEV.P(returns)` | Desviación estándar de retornos |
| **Volatilidad Anualizada** | `Vol_diaria × √252` | Volatilidad escalada a año |
| **Sharpe Ratio** | `(Ret - Rf) / Vol` | Retorno ajustado por riesgo |
| **Maximum Drawdown** | `MIN(drawdowns)` | Máxima caída desde el pico |
| **Beta** | `COV(asset, SPY) / VAR(SPY)` | Sensibilidad al mercado |
| **Tracking Error** | `STDEV(asset - benchmark)` | Desviación vs benchmark |
| **VaR Paramétrico 5%** | `μ - 1.645×σ` | Pérdida máxima esperada (95% confianza) |
| **VaR Histórico 5%** | `PERCENTILE(returns, 5%)` | Percentil 5 de retornos históricos |

## 🎯 Resultados Actuales (Mayo 2026)

| Activo | Rendimiento Anual | Volatilidad | Sharpe | Max Drawdown |
|--------|-------------------|-------------|--------|--------------|
| **AAPL** | 21.31% | 24.11% | 0.73 | -38.73% |
| **BTC** | 25.75% | 44.20% | 0.50 | -74.03% |
| **MSFT** | 22.05% | 22.97% | 0.80 | -37.33% |
| **SPY** | 11.35% | 15.12% | 0.51 | -21.14% |

## 🔧 Fórmulas Clave

### Retorno Acumulado (maneja datos faltantes)
=IF(Precio=0, Acumulado_Anterior, Acumulado_Anterior*(1+Retorno))

### Maximum Drawdown Running
=IF(Precio=0, Max_Anterior, MAX(Max_Anterior, Acumulado_Actual))

### Drawdown Diario
=(Acumulado - Max_Historico) / Max_Historico

### Sharpe Ratio
=(Rendimiento_Anual - Tasa_Libre_Riesgo) / Volatilidad_Anual

### Beta
=COVARIANCE.P(Retornos_Activo, Retornos_SPY) / VAR.P(Retornos_SPY)

📊 Dashboard
<p>El dashboard incluye:</p>

<ol>
<li>KPIs principales: 6 métricas clave para el activo seleccionado</li>
<li>Tabla comparativa: Todas las métricas para los 4 activos</li>
<li>Métricas VaR: VaR Paramétrico e Histórico al 5%</li>
<li>Gráfico de Retorno Acumulado: Evolución histórica del rendimiento</li>
<li>Gráfico de Drawdown: Visualización de caídas desde máximos</li>
<li>Gráfico Riesgo vs Retorno: Scatter plot de volatilidad vs rendimiento</li>
</ol>
<p>Selector Dinámico</p>
<p>El dashboard permite seleccionar cualquier activo y automáticamente actualiza:</p>
<ol>
<li>Los 6 KPIs superiores</li>
<li>Los gráficos de retorno y drawdown</li>
</ol>
🚀 Uso
<ol>
<li>Abrir el archivo Excel</li>
<li>Ir a la hoja 05_Dashboard</li>
<li>Seleccionar un activo en la celda C5 (dropdown)</li>
<li>Los gráficos y KPIs se actualizan automáticamente</li>
</ol>

Para actualizar datos:
<ol>
<li>Ir a 01_Data_Raw</li>
<li>Actualizar la consulta de Power Query</li>
<li>Los cálculos se propagan automáticamente a todas las hojas</li>
</ol>

⚠️ Consideraciones
- **Datos faltantes**: El modelo maneja automáticamente días sin datos (precio=0)
- **Tasa libre de riesgo**: Actualizada desde [FRED - 1-Year Treasury Bill Rate](https://fred.stlouisfed.org/series/DTB1YR)
- **Días de trading**: Se asumen 252 días/año para anualización