import os

file_path = "c:/Users/valla/OneDrive/Desktop/Projects/SIH2/frontend/index.html"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

prepend_text = """<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IndusFire AI | Industrial Thermal Intelligence Platform</title>
  
  <!-- Google Fonts: Bricolage Grotesque (headings) + Manrope (body/UI) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,500;12..96,600;12..96,700&family=Manrope:wght@300;400;500;600;700&display=swap" rel="stylesheet">

  <!-- Font Awesome 6.5.2 without SRI -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" />
  
  <!-- Chart.js -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  
  <!-- Stylesheet -->
  <link rel="stylesheet" href="style.css?v=11">
</head>
<body>
  <!-- TOP NAVBAR -->
  <nav id="navbar">
    <div class="nav-left">
      <div class="logo">
        <i class="fa-solid fa-fire-flame-curved accent-color"></i>
        <h1>IndusFire AI</h1>
      </div>
      <div class="subtitle">Industrial Thermal Intelligence Platform</div>
    </div>
    
    <div class="nav-right">
      <div class="status-indicator">
        <div class="live-dot pulse"></div>
        <span id="last-updated">Live</span>
      </div>
      """

with open(file_path, "w", encoding="utf-8") as f:
    f.write(prepend_text + content.lstrip())

print("Repaired index.html")
