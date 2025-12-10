# 🚲 **E-Scooter Risk Analysis in Dubai**

### *Identifying Micro-Mobility Accident Hotspots Using Proxy Indicators, NLP Translation, and Spatial Clustering*

---

## 📌 **Project Overview**

This project investigates the **risk patterns of e-scooter–like incidents** in Dubai despite the absence of explicit scooter labels in the raw dataset.
Using *proxy-based data creation*, *text classification*, and *spatial clustering techniques*, the analysis reveals:

* When scooter-related incidents happen
* What type of incidents occur
* Where severe incidents cluster in the city
* What environmental and exposure factors influence severity

This project aligns with Dubai’s **Smart Mobility** and **Cognitive City** vision by demonstrating how data science can extract actionable insights even from imperfect datasets.

---

## 🧠 **Key Skills Demonstrated**

✔ Proxy data creation
✔ NLP-assisted text translation & cleaning
✔ Feature engineering (time, date, severity, mobility type)
✔ Exploratory data analysis
✔ Spatial analysis & geospatial clustering (DBSCAN)
✔ Reverse geocoding & hotspot naming
✔ Interactive mapping (Plotly + OpenStreetMap)
✔ Data storytelling for urban mobility & safety analytics

---

## 📂 **Dataset Description**

**Source:** Open-city traffic incident dataset (Arabic)
**Size:** ~20k records after cleaning
**Key Fields:**

* `acci_name` — Original Arabic description of the incident
* `acci_name_en` — Translated and normalized English description
* `acci_x`, `acci_y` — Latitude & longitude
* `acci_date`, `acci_time` — Timestamp fields
* `severity_level` — Derived numeric severity score
* `micro_mobility_type` — Classifier for bicycle-like / motorcycle-like / self-fall patterns
* `likely_micro_mobility` — Boolean proxy indicator created from linguistic cues

---

## 🔧 **Proxy Label Creation**

Because the dataset contained **no scooter label**, the project used **proxy indicators** based on global micro-mobility crash research:

* Hitting sidewalks, poles, barriers → **Self-Fall (Likely Scooter)**
* “Bicycle crash”, “bicycle deterioration” → **Bicycle-Like Scooter Incident**
* “Light motorcycle crashes” → **Possible Scooter**
* Run-over cases → **Pedestrian Interaction**

This technique allowed the creation of a usable, analysis-ready dataset.

---

## 🛠 **Steps in the Analysis**

### **1️⃣ Data Cleaning & Translation**

* Arabic descriptions translated to English
* Text normalized into structured categories
* Severity level extracted from keywords
* Missing timestamps & coordinate anomalies handled

---

### **2️⃣ Feature Engineering**

Extracted:

* Hour of day
* Day of week
* Weekend vs weekday
* Month
* Mobility type
* Numeric severity
* Combined timestamp column

---

### **3️⃣ Univariate Analysis**

Insights:

* Incident counts rise sharply **between 11:00 and 17:00**
* Weekdays show slightly higher severity than weekends
* Severity is highest in **Bicycle-like** cases
* “Self-Fall” incidents are common but mostly *non-severe*

---

### **4️⃣ Bivariate Analysis**

* **Mobility type × hour** → Bicycle-like incidents show high midday activity
* **Severity × time** → Nocturnal hours have slightly higher severity averages
* **Mobility type × weekend** → Higher incident counts on weekdays → **commute-driven mobility**

---

### **5️⃣ Spatial Analysis (Phase 3)**

#### **DBSCAN clustering (eps = 0.015, min_samples = 15)** identified **five severe accident hotspots**:

| Cluster | Hotspot Name                    | Incidents | Share |
| ------- | ------------------------------- | --------- | ----- |
| 0       | **Jumeirah – Umm Suqeim**       | 22        | 22.4% |
| 1       | **Al Bada’a / City Walk**       | 17        | 17.3% |
| 2       | **Business Bay – Marasi Drive** | 15        | 15.3% |
| 3       | **Deira – Al Muteena**          | 27        | 27.6% |
| 4       | **Dubai Marina – SZR South**    | 17        | 17.3% |

These hotspots correspond to:

* tourist-heavy zones
* mixed-traffic corridors
* dense pedestrian areas
* shared-lane environments

#### **Reverse geocoding** using OpenStreetMap was used to name hotspots based on centroid coordinates.

---

### **6️⃣ Interactive Mapping**

Created using **Plotly Mapbox** with:

* color-coded clusters
* labeled hotspots
* hover details: severity, hour, type
* panning, zooming, and interactive exploration

---

## 🗺️ **Key Insight: Severe Scooter Crashes Follow Urban Corridors**

Across Dubai, severe bicycle-like scooter crashes **cluster tightly** along five multimodal corridors:

* Dubai Marina → JBR
* Business Bay waterfront
* Deira commercial district
* Jumeirah beachfront corridor
* Al Bada’a urban grid

These areas share characteristics:

* high exposure
* complex pedestrian + vehicle mixing
* constrained or inconsistent infrastructure
* heavy tourist & last-mile mobility activity

This suggests **urban design** plays a greater role in severity than individual behaviour.

---

## 🚀 **Next Steps (Phase 4)**

Possible extensions:

### 🔹 **Risk Scoring Model**

Predict severity probability based on:

* location
* time
* mobility type
* urban environment features

### 🔹 **Predictive Hotspot Modeling**

Forecast where future severe incidents may occur.

### 🔹 **Policy Simulation**

Evaluate:

* dedicated scooter lanes
* reduced speed zones
* improved signage

### 🔹 **Integration With Real-Time Data**

Overlay weather, traffic density, scooter trip data.

---

## ⭐ **Why This Project Matters**

This project shows how robust insights can be extracted even when datasets are incomplete, unstructured, or unlabeled — a situation common in real-world analytics.

Dubai’s push toward **safer, smarter mobility** makes this type of analysis valuable for:

* RTA
* Urban planners
* Delivery fleet operators
* Micro-mobility startups
* Policy design teams

