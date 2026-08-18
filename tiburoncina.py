import streamlit as st

st.set_page_config(page_title="Océano de Calma", layout="centered")

html_tiburon_completo = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<style>
    body {
        margin: 0;
        padding: 0;
        background: #020617;
        color: #e2e8f0;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        overflow: hidden;
    }

    .main-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 15px;
        max-width: 750px;
        margin: 0 auto;
    }

    .title-box {
        text-align: center;
        margin-bottom: 12px;
    }

    .title-box h1 {
        font-weight: 300;
        font-size: 22px;
        color: #7dd3fc;
        margin: 0 0 4px 0;
        letter-spacing: 2px;
        text-shadow: 0 0 10px rgba(56, 189, 248, 0.3);
    }

    .title-box p {
        font-size: 13px;
        color: #38bdf8;
        margin: 0;
        font-style: italic;
        opacity: 0.8;
    }

    .ocean-wrapper {
        position: relative;
        width: 100%;
        max-width: 680px;
        height: 420px;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.8), 0 0 30px rgba(14, 165, 233, 0.2);
        border: 1px solid rgba(56, 189, 248, 0.25);
    }

    canvas {
        display: block;
        width: 100%;
        height: 100%;
    }

    .note-card {
        margin-top: 18px;
        background: rgba(15, 23, 42, 0.75);
        border: 1px solid rgba(56, 189, 248, 0.25);
        border-radius: 12px;
        padding: 18px 22px;
        backdrop-filter: blur(10px);
        width: 100%;
        box-sizing: border-box;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
    }

    .note-card p {
        margin: 0;
        font-size: 15px;
        color: #bae6fd;
        line-height: 1.6;
        text-align: center;
        font-weight: 400;
        letter-spacing: 0.5px;
    }
</style>
</head>
<body>

<div class="main-container">
    <div class="title-box">
        <h1>Océano Infinito ✨</h1>
        <p>Un respiro bajo el agua para relajar la mente.</p>
    </div>

    <div class="ocean-wrapper">
        <canvas id="oceanCanvas"></canvas>
    </div>

    <div class="note-card">
        <p>
            Para que sepas que estoy aqui para ti, y que todo estara bien :)
        </p>
    </div>
</div>

<script>
const canvas = document.getElementById('oceanCanvas');
const ctx = canvas.getContext('2d');

function resizeCanvas() {
    canvas.width = canvas.parentElement.clientWidth;
    canvas.height = canvas.parentElement.clientHeight;
}
resizeCanvas();

const plankton = [];
for (let i = 0; i < 80; i++) {
    plankton.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        radius: Math.random() * 2 + 0.3,
        speed: Math.random() * 0.3 + 0.08,
        alpha: Math.random() * 0.7 + 0.2,
        swing: Math.random() * Math.PI * 2,
        color: Math.random() > 0.4 ? '#38bdf8' : '#a7f3d0'
    });
}

const jellyfishList = [
    { x: 100, y: 300, scale: 0.6, speed: 0.25, time: 0 },
    { x: 520, y: 220, scale: 0.45, speed: 0.2, time: 2 },
    { x: 380, y: 350, scale: 0.35, speed: 0.18, time: 4 }
];

function drawJellyfish(jelly) {
    ctx.save();
    ctx.translate(jelly.x, jelly.y);
    ctx.scale(jelly.scale, jelly.scale);

    const pulse = Math.sin(jelly.time) * 0.15 + 0.85;

    ctx.beginPath();
    ctx.arc(0, 0, 20 * pulse, Math.PI, 0, false);
    ctx.quadraticCurveTo(0, 10, -20 * pulse, 0);
    
    let jGrad = ctx.createRadialGradient(0, -5, 2, 0, 0, 20);
    jGrad.addColorStop(0, 'rgba(192, 132, 252, 0.7)');
    jGrad.addColorStop(0.6, 'rgba(56, 189, 248, 0.4)');
    jGrad.addColorStop(1, 'rgba(125, 211, 252, 0.05)');
    ctx.fillStyle = jGrad;
    ctx.fill();

    ctx.strokeStyle = "rgba(192, 132, 252, 0.6)";
    ctx.lineWidth = 1;
    ctx.stroke();

    ctx.strokeStyle = "rgba(186, 230, 253, 0.45)";
    ctx.lineWidth = 1;
    for (let t = -12; t <= 12; t += 6) {
        ctx.beginPath();
        ctx.moveTo(t, 2);
        let wave = Math.sin(jelly.time * 2 + t) * 4;
        ctx.quadraticCurveTo(t + wave, 25, t - wave, 45);
        ctx.stroke();
    }

    ctx.restore();
}

let sharkX = -320;
let sharkY = canvas.height / 2;
let sharkSpeed = 0.75;
let swimTime = 0;

function drawRealWhaleShark(x, y, scale) {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(scale, scale);

    const wave1 = Math.sin(swimTime) * 6;
    const wave2 = Math.sin(swimTime - 0.8) * 3;
    const wave3 = Math.sin(swimTime - 1.5) * 1;

    ctx.save();
    ctx.translate(0, 45);
    ctx.scale(1, 0.25);
    ctx.beginPath();
    ctx.arc(0, 0, 160, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(1, 10, 25, 0.35)";
    ctx.filter = "blur(12px)";
    ctx.fill();
    ctx.restore();

    ctx.save();
    ctx.translate(-160 + wave1, 0);
    ctx.rotate(wave1 * 0.03);
    
    let tailGrad = ctx.createLinearGradient(-40, -90, 10, 80);
    tailGrad.addColorStop(0, '#0f2942');
    tailGrad.addColorStop(0.5, '#1e3e5c');
    tailGrad.addColorStop(1, '#0a1d30');

    ctx.beginPath();
    ctx.moveTo(0, -8);
    ctx.quadraticCurveTo(-18, -60, -45, -105);
    ctx.quadraticCurveTo(-18, -42, 10, -5);
    ctx.quadraticCurveTo(-12, 40, -32, 75);
    ctx.quadraticCurveTo(-10, 25, 0, 8);
    ctx.closePath();
    ctx.fillStyle = tailGrad;
    ctx.fill();
    ctx.strokeStyle = "rgba(56, 189, 248, 0.2)";
    ctx.stroke();
    ctx.restore();

    ctx.beginPath();
    ctx.moveTo(-100 + wave2, -18);
    ctx.quadraticCurveTo(-120 + wave2, -38, -132 + wave2, -36);
    ctx.quadraticCurveTo(-110 + wave2, -16, -90 + wave2, -15);
    ctx.fillStyle = '#11283d';
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(-15 + wave2, -28);
    ctx.quadraticCurveTo(-42 + wave2, -85, -62 + wave2, -82);
    ctx.quadraticCurveTo(-40 + wave2, -32, -3 + wave2, -26);
    ctx.fillStyle = '#173552';
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(35 + wave3, 15);
    ctx.quadraticCurveTo(10 + wave3, 85, -35 + wave3, 102);
    ctx.quadraticCurveTo(5 + wave3, 50, 15 + wave3, 18);
    ctx.fillStyle = '#0d2136';
    ctx.fill();

    let bodyGrad = ctx.createLinearGradient(-160, -40, 150, 40);
    bodyGrad.addColorStop(0, '#0a1a2a');
    bodyGrad.addColorStop(0.25, '#163654');
    bodyGrad.addColorStop(0.65, '#204870');
    bodyGrad.addColorStop(0.9, '#1a3c5e');
    bodyGrad.addColorStop(1, '#11273c');

    ctx.beginPath();
    ctx.moveTo(140 + wave3, -16);
    ctx.quadraticCurveTo(150 + wave3, 0, 140 + wave3, 16);
    ctx.quadraticCurveTo(80 + wave3, 38, 10 + wave2, 32);
    ctx.quadraticCurveTo(-70 + wave2, 24, -160 + wave1, 6);
    ctx.lineTo(-160 + wave1, -6);
    ctx.quadraticCurveTo(-70 + wave2, -32, 10 + wave2, -35);
    ctx.quadraticCurveTo(80 + wave3, -36, 140 + wave3, -16);
    ctx.closePath();
    ctx.fillStyle = bodyGrad;
    ctx.fill();

    let bellyGrad = ctx.createLinearGradient(0, 0, 0, 35);
    bellyGrad.addColorStop(0, 'rgba(224, 242, 254, 0)');
    bellyGrad.addColorStop(1, 'rgba(203, 213, 225, 0.45)');

    ctx.beginPath();
    ctx.moveTo(135 + wave3, 10);
    ctx.quadraticCurveTo(80 + wave3, 36, 10 + wave2, 30);
    ctx.quadraticCurveTo(-70 + wave2, 22, -155 + wave1, 5);
    ctx.quadraticCurveTo(-70 + wave2, 10, 10 + wave2, 10);
    ctx.quadraticCurveTo(80 + wave3, 12, 135 + wave3, 10);
    ctx.fillStyle = bellyGrad;
    ctx.fill();

    ctx.strokeStyle = "rgba(56, 189, 248, 0.25)";
    ctx.lineWidth = 1.2;
    
    ctx.beginPath();
    ctx.moveTo(120 + wave3, -18);
    ctx.quadraticCurveTo(20 + wave2, -22, -120 + wave1, -10);
    ctx.stroke();

    ctx.beginPath();
    ctx.moveTo(110 + wave3, -6);
    ctx.quadraticCurveTo(10 + wave2, -8, -130 + wave1, -4);
    ctx.stroke();

    ctx.save();
    ctx.fillStyle = "rgba(240, 249, 255, 0.85)";
    
    const gridCols = [
        { x: 110, w: wave3, count: 3, spread: 8 },
        { x: 85,  w: wave3, count: 5, spread: 10 },
        { x: 60,  w: wave3, count: 6, spread: 11 },
        { x: 35,  w: wave2, count: 6, spread: 12 },
        { x: 10,  w: wave2, count: 6, spread: 11 },
        { x: -15, w: wave2, count: 5, spread: 10 },
        { x: -40, w: wave2, count: 5, spread: 9 },
        { x: -65, w: wave2, count: 4, spread: 8 },
        { x: -90, w: wave1, count: 3, spread: 7 },
        { x: -115,w: wave1, count: 2, spread: 5 }
    ];

    gridCols.forEach(col => {
        let posX = col.x + col.w;
        let startY = -(col.count * col.spread) / 2 - 2;

        ctx.beginPath();
        ctx.moveTo(posX, startY - 2);
        ctx.lineTo(posX, startY + (col.count * col.spread) + 2);
        ctx.strokeStyle = "rgba(224, 242, 254, 0.2)";
        ctx.lineWidth = 0.8;
        ctx.stroke();

        for (let i = 0; i < col.count; i++) {
            let posY = startY + (i * col.spread);
            ctx.beginPath();
            let r = (i === 0 || i === col.count - 1) ? 1.4 : 2.2;
            ctx.arc(posX, posY, r, 0, Math.PI * 2);
            ctx.fill();
        }
    });
    ctx.restore();

    ctx.beginPath();
    ctx.moveTo(48 + wave3, 6);
    ctx.quadraticCurveTo(25 + wave3, 90, -28 + wave3, 122);
    ctx.quadraticCurveTo(-2 + wave3, 65, 18 + wave3, 12);
    ctx.closePath();
    
    let pecGrad = ctx.createLinearGradient(0, 0, -20, 110);
    pecGrad.addColorStop(0, '#1c4268');
    pecGrad.addColorStop(1, '#0d2238');
    ctx.fillStyle = pecGrad;
    ctx.fill();
    ctx.strokeStyle = "rgba(125, 211, 252, 0.35)";
    ctx.lineWidth = 1;
    ctx.stroke();

    ctx.fillStyle = "rgba(240, 249, 255, 0.6)";
    [ {x:25, y:30}, {x:15, y:48}, {x:5, y:66}, {x:-5, y:84} ].forEach(pt => {
        ctx.beginPath();
        ctx.arc(pt.x + wave3, pt.y, 1.6, 0, Math.PI * 2);
        ctx.fill();
    });

    ctx.strokeStyle = "rgba(2, 132, 199, 0.5)";
    ctx.lineWidth = 1.5;
    for (let b = 0; b < 5; b++) {
        ctx.beginPath();
        let bx = 95 - (b * 6) + wave3;
        ctx.moveTo(bx, -4);
        ctx.lineTo(bx - 2, 8);
        ctx.stroke();
    }

    ctx.beginPath();
    ctx.arc(125 + wave3, -12, 2, 0, Math.PI * 2);
    ctx.fillStyle = "#03101e";
    ctx.fill();

    ctx.shadowColor = 'rgba(56, 189, 248, 0.35)';
    ctx.shadowBlur = 18;

    ctx.restore();
}

function drawGodRays() {
    ctx.save();
    for (let r = 0; r < 5; r++) {
        let rayX = (canvas.width / 4) * r + Math.sin(swimTime * 0.5 + r) * 30;
        let rayGrad = ctx.createLinearGradient(rayX, 0, rayX + 80, canvas.height);
        rayGrad.addColorStop(0, 'rgba(186, 230, 253, 0.12)');
        rayGrad.addColorStop(1, 'rgba(186, 230, 253, 0)');

        ctx.beginPath();
        ctx.moveTo(rayX - 20, 0);
        ctx.lineTo(rayX + 60, 0);
        ctx.lineTo(rayX + 160, canvas.height);
        ctx.lineTo(rayX + 20, canvas.height);
        ctx.closePath();
        ctx.fillStyle = rayGrad;
        ctx.fill();
    }
    ctx.restore();
}

function animate() {
    let bgGrad = ctx.createLinearGradient(0, 0, 0, canvas.height);
    bgGrad.addColorStop(0, '#07192f');
    bgGrad.addColorStop(0.5, '#030e1e');
    bgGrad.addColorStop(1, '#01050d');
    ctx.fillStyle = bgGrad;
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    drawGodRays();

    jellyfishList.forEach(jelly => {
        jelly.y -= jelly.speed;
        jelly.time += 0.03;
        if (jelly.y < -40) {
            jelly.y = canvas.height + 40;
            jelly.x = Math.random() * (canvas.width - 100) + 50;
        }
        drawJellyfish(jelly);
    });

    plankton.forEach(p => {
        p.swing += 0.02;
        p.y -= p.speed;
        p.x += Math.sin(p.swing) * 0.3;

        ctx.beginPath();
        ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
        ctx.fillStyle = p.color;
        ctx.globalAlpha = p.alpha;
        ctx.fill();
        ctx.globalAlpha = 1.0;

        if (p.y < -10) {
            p.y = canvas.height + 10;
            p.x = Math.random() * canvas.width;
        }
    });

    sharkX += sharkSpeed;
    sharkY += Math.sin(swimTime * 0.4) * 0.35;
    swimTime += 0.035;

    if (sharkX - 220 > canvas.width) {
        sharkX = -280;
        sharkY = Math.random() * (canvas.height - 200) + 100;
    }

    drawRealWhaleShark(sharkX, sharkY, 0.95);

    requestAnimationFrame(animate);
}

animate();
window.addEventListener('resize', resizeCanvas);
</script>
</body>
</html>
"""

st.components.v1.html(html_tiburon_completo, height=620, scrolling=False)