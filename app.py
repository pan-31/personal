import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="For Dipanshu",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        html,
        body,
        [data-testid="stAppViewContainer"],
        [data-testid="stApp"] {
            margin: 0 !important;
            padding: 0 !important;
            background: #020308 !important;
        }

        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        footer {
            display: none !important;
        }

        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: none !important;
        }

        iframe {
            border: none !important;
            display: block !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


html = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">

<meta
    name="viewport"
    content="width=device-width, initial-scale=1.0"
>

<title>For Dipanshu</title>


<style>

/* =========================================================
   BASE
========================================================= */

* {
    box-sizing: border-box;
}

html,
body {

    margin: 0;
    padding: 0;

    width: 100%;
    height: 100%;

    overflow: hidden;

    background: #020308;

    font-family:
        -apple-system,
        BlinkMacSystemFont,
        "Segoe UI",
        sans-serif;
}


#app {

    position: relative;

    width: 100%;
    height: 100vh;

    min-height: 650px;

    overflow: hidden;

    background:

        radial-gradient(
            ellipse at 50% 48%,
            rgba(38, 41, 68, 0.16),
            transparent 58%
        ),

        radial-gradient(
            ellipse at 50% 100%,
            rgba(30, 30, 55, 0.08),
            transparent 45%
        ),

        #020308;
}


/* =========================================================
   CANVAS
========================================================= */

canvas {

    position: absolute;

    inset: 0;

    width: 100%;
    height: 100%;
}

#backgroundCanvas {

    z-index: 1;
}

#starCanvas {

    z-index: 5;
}


/* =========================================================
   INTRO
========================================================= */

.intro {

    position: absolute;

    z-index: 20;

    top: 12.5%;

    left: 50%;

    transform:
        translateX(-50%);

    width: min(750px, 90vw);

    text-align: center;

    pointer-events: none;

    transition:
        opacity 1.2s ease,
        transform 1.2s ease;
}

.intro.hide {

    opacity: 0;

    transform:
        translateX(-50%)
        translateY(-18px);
}


.eyebrow {

    font-size: 9px;

    letter-spacing: 5px;

    text-transform: uppercase;

    color:
        rgba(255,255,255,0.25);

    margin-bottom: 20px;
}


.intro-title {

    font-size:
        clamp(23px, 3.2vw, 32px);

    line-height: 1.4;

    font-weight: 300;

    letter-spacing: 0.1px;

    color:
        rgba(250,251,255,0.90);
}


.intro-subtitle {

    margin-top: 13px;

    font-size: 12px;

    line-height: 1.7;

    letter-spacing: 0.7px;

    color:
        rgba(255,255,255,0.29);
}


/* =========================================================
   DISCOVER HINT
========================================================= */

.hint {

    position: absolute;

    z-index: 20;

    left: 50%;

    bottom: 10%;

    transform:
        translateX(-50%);

    text-align: center;

    pointer-events: none;

    opacity: 0;

    transition:
        opacity 0.8s ease;
}

.hint.show {

    opacity: 1;
}


.hint-text {

    font-size: 9px;

    letter-spacing: 3px;

    text-transform: uppercase;

    color:
        rgba(255,255,255,0.22);
}


/* =========================================================
   COUNTER
========================================================= */

.counter {

    position: absolute;

    z-index: 20;

    left: 50%;

    bottom: 5.5%;

    transform:
        translateX(-50%);

    text-align: center;

    opacity: 0;

    pointer-events: none;

    transition:
        opacity 0.7s ease;
}

.counter.show {

    opacity: 1;
}


.counter-text {

    font-size: 9px;

    letter-spacing: 3px;

    color:
        rgba(255,255,255,0.22);
}


.counter-track {

    width: 135px;

    height: 1px;

    margin:
        9px auto 0;

    background:
        rgba(255,255,255,0.06);

    overflow: hidden;
}


.counter-fill {

    width: 0%;

    height: 100%;

    background:
        rgba(235,238,255,0.60);

    transition:
        width 0.6s ease;
}


/* =========================================================
   MESSAGE
========================================================= */

.message {

    position: absolute;

    z-index: 30;

    left: 50%;

    top: 50%;

    transform:
        translate(-50%, -50%)
        translateY(16px);

    width: min(680px, 86vw);

    text-align: center;

    opacity: 0;

    pointer-events: none;

    transition:
        opacity 0.8s ease,
        transform 0.8s ease;
}

.message.show {

    opacity: 1;

    transform:
        translate(-50%, -50%)
        translateY(0);
}


.message-number {

    font-size: 9px;

    letter-spacing: 5px;

    color:
        rgba(255,255,255,0.20);

    margin-bottom: 22px;
}


.message-text {

    font-size:
        clamp(19px, 2.75vw, 29px);

    line-height: 1.68;

    font-weight: 300;

    letter-spacing: 0.05px;

    color:
        rgba(248,249,255,0.91);
}


.message-line {

    width: 27px;

    height: 1px;

    margin:
        24px auto 0;

    background:
        rgba(255,255,255,0.22);
}


/* =========================================================
   FINAL NAME SCREEN
========================================================= */

.name-screen {

    position: absolute;

    z-index: 40;

    inset: 0;

    display: flex;

    flex-direction: column;

    align-items: center;

    justify-content: center;

    text-align: center;

    opacity: 0;

    transform:
        scale(0.96);

    pointer-events: none;

    transition:
        opacity 2s ease,
        transform 2s ease;
}

.name-screen.show {

    opacity: 1;

    transform:
        scale(1);
}


/* =========================================================
   NAME
========================================================= */

.name {

    font-size:
        clamp(42px, 8vw, 90px);

    font-weight: 200;

    letter-spacing:
        clamp(7px, 1.8vw, 20px);

    margin-left:
        clamp(7px, 1.8vw, 20px);

    color:
        rgba(249,250,255,0.96);

    text-shadow:

        0 0 15px
        rgba(225,229,255,0.55),

        0 0 48px
        rgba(180,190,255,0.17);
}


.name-line {

    width: 34px;

    height: 1px;

    margin:
        28px 0 21px;

    background:
        rgba(255,255,255,0.24);
}


.name-caption {

    width:
        min(570px, 84vw);

    font-size: 13px;

    line-height: 1.9;

    letter-spacing: 0.9px;

    color:
        rgba(255,255,255,0.39);
}


/* =========================================================
   FINAL MESSAGE
========================================================= */

.final-message {

    position: absolute;

    z-index: 50;

    inset: 0;

    display: flex;

    flex-direction: column;

    align-items: center;

    justify-content: center;

    text-align: center;

    opacity: 0;

    transform:
        translateY(15px);

    pointer-events: none;

    transition:
        opacity 1.3s ease,
        transform 1.3s ease;
}

.final-message.show {

    opacity: 1;

    transform:
        translateY(0);
}


.final-small {

    font-size: 9px;

    letter-spacing: 5px;

    text-transform: uppercase;

    color:
        rgba(255,255,255,0.22);

    margin-bottom: 25px;
}


.final-text {

    width:
        min(650px, 86vw);

    font-size:
        clamp(21px, 3vw, 31px);

    line-height: 1.68;

    font-weight: 300;

    color:
        rgba(248,249,255,0.92);
}


.final-sign {

    margin-top: 25px;

    font-size: 10px;

    letter-spacing: 2px;

    color:
        rgba(255,255,255,0.29);
}


/* =========================================================
   REPLAY
========================================================= */

.replay {

    position: absolute;

    z-index: 70;

    right: 22px;

    bottom: 18px;

    border: none;

    background: transparent;

    color:
        rgba(255,255,255,0.18);

    font-size: 9px;

    letter-spacing: 2px;

    text-transform: uppercase;

    cursor: pointer;

    opacity: 0;

    pointer-events: none;

    transition:
        opacity 0.7s ease,
        color 0.3s ease;
}

.replay.show {

    opacity: 1;

    pointer-events: auto;
}

.replay:hover {

    color:
        rgba(255,255,255,0.62);
}


/* =========================================================
   MOBILE
========================================================= */

@media (max-width: 600px) {

    #app {

        min-height: 600px;
    }

    .intro {

        top: 10%;
    }

    .intro-subtitle {

        padding:
            0 25px;

        line-height:
            1.8;
    }

    .message-text {

        font-size:
            20px;

        line-height:
            1.62;
    }

    .name {

        letter-spacing:
            5px;

        margin-left:
            5px;
    }

    .name-caption {

        font-size:
            12px;

        padding:
            0 12px;
    }

    .final-text {

        font-size:
            21px;

        padding:
            0 10px;
    }
}

</style>

</head>


<body>


<div id="app">


    <canvas id="backgroundCanvas"></canvas>

    <canvas id="starCanvas"></canvas>


    <!-- =====================================================
         INTRO
    ====================================================== -->

    <div
        class="intro"
        id="intro"
    >

        <div class="eyebrow">
            just something I wanted you to know
        </div>

        <div class="intro-title">
            I don't say these things enough.
        </div>

        <div class="intro-subtitle">
            So I left a few of them among the stars.
        </div>

    </div>


    <!-- =====================================================
         HINT
    ====================================================== -->

    <div
        class="hint"
        id="hint"
    >

        <div class="hint-text">
            find the little light
        </div>

    </div>


    <!-- =====================================================
         COUNTER
    ====================================================== -->

    <div
        class="counter"
        id="counter"
    >

        <div
            class="counter-text"
            id="counterText"
        >
            0 / 25
        </div>

        <div class="counter-track">

            <div
                class="counter-fill"
                id="counterFill"
            ></div>

        </div>

    </div>


    <!-- =====================================================
         MESSAGE
    ====================================================== -->

    <div
        class="message"
        id="message"
    >

        <div
            class="message-number"
            id="messageNumber"
        ></div>

        <div
            class="message-text"
            id="messageText"
        ></div>

        <div class="message-line"></div>

    </div>


    <!-- =====================================================
         NAME
    ====================================================== -->

    <div
        class="name-screen"
        id="nameScreen"
    >

        <div class="name">
            DIPANSHU
        </div>

        <div class="name-line"></div>

        <div class="name-caption">

            You deserve the whole universe,
            the Milky Way,
            and every beautiful star in it.

            <br>

            And somehow,
            even that feels too small.

        </div>

    </div>


    <!-- =====================================================
         FINAL
    ====================================================== -->

    <div
        class="final-message"
        id="finalMessage"
    >

        <div class="final-small">
            one last thing
        </div>

        <div class="final-text">

            I'm really glad you exist.

            <br><br>

            Whatever life brings you,
            I hope it is gentle with you.

        </div>

        <div class="final-sign">
            I love and respect you. Always.
        </div>

    </div>


    <!-- =====================================================
         REPLAY
    ====================================================== -->

    <button
        class="replay"
        id="replay"
    >
        replay
    </button>


</div>


<script>


/* =========================================================
   ELEMENTS
========================================================= */

const app =
    document.getElementById(
        "app"
    );

const backgroundCanvas =
    document.getElementById(
        "backgroundCanvas"
    );

const starCanvas =
    document.getElementById(
        "starCanvas"
    );

const background =
    backgroundCanvas.getContext(
        "2d"
    );

const ctx =
    starCanvas.getContext(
        "2d"
    );

const intro =
    document.getElementById(
        "intro"
    );

const hint =
    document.getElementById(
        "hint"
    );

const counter =
    document.getElementById(
        "counter"
    );

const counterText =
    document.getElementById(
        "counterText"
    );

const counterFill =
    document.getElementById(
        "counterFill"
    );

const message =
    document.getElementById(
        "message"
    );

const messageNumber =
    document.getElementById(
        "messageNumber"
    );

const messageText =
    document.getElementById(
        "messageText"
    );

const nameScreen =
    document.getElementById(
        "nameScreen"
    );

const finalMessage =
    document.getElementById(
        "finalMessage"
    );

const replay =
    document.getElementById(
        "replay"
    );


/* =========================================================
   25 PERSONAL THOUGHTS
========================================================= */

const thoughts = [

    "I don't know if you realise how pretty you are. I hope you do, sometimes.",

    "I really love your smile. There is something about it that makes everything feel a little lighter.",

    "Your eyes are so beautiful. I could probably look at them for a little longer than I should.",

    "I notice your face more than I tell you. There is something so lovely about the way everything about you fits together.",

    "Sometimes I just look at you and quietly think, you're really beautiful.",


    "But somehow, it's the person behind that beautiful face that I admire even more.",

    "I love how seriously you take the things that matter to you.",

    "I notice how hard you work, even when you don't say anything about it.",

    "There is something very gentle about you that I hope you never lose.",

    "I hope you know that the little things you do are noticed too.",


    "I know you believe life should be a little difficult, because challenges make it interesting.",

    "And I understand that. But if I could wish something for you, I'd wish for life to be a little softer sometimes.",

    "I hope you get days where nothing needs to be fixed, solved, or fought through.",

    "I hope some of the things that trouble you quietly find their way out of your life.",

    "And I hope happiness finds you without you having to work so hard for it.",


    "I want you to have the kind of success that makes you genuinely happy, not just proud.",

    "I want there to be more peaceful mornings, more reasons to smile, and fewer things keeping you awake.",

    "I hope you get everything you've worked quietly for, even the things you don't talk about.",

    "If I could give you anything, I'd probably give you the whole universe, just because I think you'd look good owning it.",

    "And then I'd still wonder if I should have given you more.",


    "I hope one day you see yourself a little more kindly, the way I sometimes see you.",

    "I hope you never become so busy becoming better that you forget to appreciate the person you already are.",

    "I really admire who you are, not just everything you are trying to become.",

    "I may not always know how to say these things, but I quietly wish so many good things for you.",

    "More than anything, I just hope life is gentle with you. You deserve a little softness too."

];


/* =========================================================
   STATE
========================================================= */

const STATE = {

    DISCOVER: "discover",

    MESSAGE: "message",

    GALAXY: "galaxy",

    NAME: "name",

    FINAL: "final"

};


let state =
    STATE.DISCOVER;

let current =
    0;

let width =
    0;

let height =
    0;

let dpr =
    1;

let backgroundStars =
    [];

let stars =
    [];

let mouseX =
    -1000;

let mouseY =
    -1000;

let galaxyProgress =
    0;

let galaxyStarted =
    0;


/* =========================================================
   RESIZE
========================================================= */

function resize() {

    width =
        app.clientWidth;

    height =
        app.clientHeight;

    dpr =
        Math.min(
            window.devicePixelRatio || 1,
            2
        );


    backgroundCanvas.width =
        width * dpr;

    backgroundCanvas.height =
        height * dpr;

    starCanvas.width =
        width * dpr;

    starCanvas.height =
        height * dpr;


    backgroundCanvas.style.width =
        width + "px";

    backgroundCanvas.style.height =
        height + "px";

    starCanvas.style.width =
        width + "px";

    starCanvas.style.height =
        height + "px";


    background.setTransform(
        dpr,
        0,
        0,
        dpr,
        0,
        0
    );

    ctx.setTransform(
        dpr,
        0,
        0,
        dpr,
        0,
        0
    );


    createBackgroundStars();

    createStars();
}

window.addEventListener(
    "resize",
    resize
);


/* =========================================================
   BACKGROUND STARS
========================================================= */

function createBackgroundStars() {

    backgroundStars = [];

    const count =
        Math.min(
            280,
            Math.floor(
                width *
                height /
                4500
            )
        );


    for (
        let i = 0;
        i < count;
        i++
    ) {

        backgroundStars.push({

            x:
                Math.random() *
                width,

            y:
                Math.random() *
                height,

            radius:
                Math.random() *
                0.8 +
                0.12,

            opacity:
                Math.random() *
                0.25 +
                0.025,

            phase:
                Math.random() *
                Math.PI *
                2,

            speed:
                Math.random() *
                0.0008 +
                0.0002

        });

    }

}


/* =========================================================
   CREATE 25 MAIN STARS
========================================================= */

function createStars() {

    stars = [];


    const centerX =
        width / 2;

    const centerY =
        height / 2;


    /*
       Organic spiral distribution.

       The stars are intentionally not
       arranged into letters.
    */

    for (
        let i = 0;
        i < 25;
        i++
    ) {

        const angle =
            i *
            2.399963;


        const radius =
            90 +
            Math.sqrt(
                i / 25
            ) *
            Math.min(
                width,
                height
            ) *
            0.34;


        const x =
            centerX +
            Math.cos(
                angle
            ) *
            radius;


        const y =
            centerY +
            Math.sin(
                angle
            ) *
            radius *
            0.64;


        stars.push({

            baseX:
                x,

            baseY:
                y,

            x:
                x,

            y:
                y,

            angle:
                angle,

            radius:
                radius,

            phase:
                Math.random() *
                Math.PI *
                2,

            found:
                false

        });

    }

}


/* =========================================================
   BACKGROUND ANIMATION
========================================================= */

function drawBackground(
    time
) {

    background.clearRect(
        0,
        0,
        width,
        height
    );


    backgroundStars.forEach(
        star => {

            const opacity =
                star.opacity +
                Math.sin(
                    time *
                    star.speed +
                    star.phase
                ) *
                0.04;


            background.beginPath();


            background.arc(
                star.x,
                star.y,
                star.radius,
                0,
                Math.PI * 2
            );


            background.fillStyle =
                "rgba(215,220,235," +
                Math.max(
                    0.01,
                    opacity
                ) +
                ")";


            background.fill();

        }
    );

}


/* =========================================================
   DRAW MAIN STARS
========================================================= */

function drawStars(
    time
) {

    ctx.clearRect(
        0,
        0,
        width,
        height
    );


    stars.forEach(
        (
            star,
            index
        ) => {


            let x =
                star.baseX;

            let y =
                star.baseY;


            /*
               Gentle floating motion
               while discovering stars.
            */

            if (
                state ===
                STATE.DISCOVER ||
                state ===
                STATE.MESSAGE
            ) {

                x +=
                    Math.sin(
                        time *
                        0.00045 +
                        star.phase
                    ) *
                    3.5;

                y +=
                    Math.cos(
                        time *
                        0.00040 +
                        star.phase
                    ) *
                    3.5;

            }


            /*
               During final galaxy:

               All stars move into
               a soft circular halo.
            */

            if (
                state ===
                STATE.GALAXY ||
                state ===
                STATE.NAME ||
                state ===
                STATE.FINAL
            ) {


                const finalAngle =
                    (
                        index /
                        25
                    ) *
                    Math.PI *
                    2;


                const finalRadius =
                    110 +
                    (
                        index % 5
                    ) *
                    16;


                const targetX =
                    width / 2 +
                    Math.cos(
                        finalAngle
                    ) *
                    finalRadius;


                const targetY =
                    height / 2 +
                    Math.sin(
                        finalAngle
                    ) *
                    finalRadius *
                    0.56;


                const eased =
                    galaxyProgress *
                    galaxyProgress *
                    (
                        3 -
                        2 *
                        galaxyProgress
                    );


                x =
                    star.baseX +
                    (
                        targetX -
                        star.baseX
                    ) *
                    eased;


                y =
                    star.baseY +
                    (
                        targetY -
                        star.baseY
                    ) *
                    eased;

            }


            /*
               Active star.

               Only ONE star is active
               at a time.
            */

            const active =
                state ===
                STATE.DISCOVER &&
                index === current;


            const found =
                star.found;


            let radius =
                active
                    ? 4
                    : found
                        ? 2.8
                        : 1.5;


            /*
               Cursor proximity.
            */

            const dx =
                x -
                mouseX;

            const dy =
                y -
                mouseY;


            const distance =
                Math.sqrt(
                    dx * dx +
                    dy * dy
                );


            if (
                active &&
                distance < 75
            ) {

                radius +=
                    (
                        1 -
                        distance / 75
                    ) *
                    2;

            }


            /*
               Glow.
            */

            if (
                active ||
                found ||
                state ===
                STATE.GALAXY ||
                state ===
                STATE.NAME ||
                state ===
                STATE.FINAL
            ) {


                const glowRadius =
                    active
                        ? 30
                        : 17;


                const gradient =
                    ctx.createRadialGradient(
                        x,
                        y,
                        0,
                        x,
                        y,
                        glowRadius
                    );


                gradient.addColorStop(
                    0,
                    active
                        ? "rgba(255,255,255,0.30)"
                        : "rgba(230,235,255,0.13)"
                );


                gradient.addColorStop(
                    1,
                    "rgba(230,235,255,0)"
                );


                ctx.beginPath();


                ctx.arc(
                    x,
                    y,
                    glowRadius,
                    0,
                    Math.PI * 2
                );


                ctx.fillStyle =
                    gradient;


                ctx.fill();

            }


            /*
               Star itself.
            */

            ctx.beginPath();


            ctx.arc(
                x,
                y,
                radius,
                0,
                Math.PI * 2
            );


            ctx.fillStyle =
                active
                    ? "rgba(255,255,255,0.98)"
                    : found
                        ? "rgba(240,243,255,0.85)"
                        : "rgba(205,212,230,0.34)";


            ctx.fill();

        }
    );


    /*
       Subtle halo during final reveal.
    */

    if (
        state ===
        STATE.GALAXY ||
        state ===
        STATE.NAME ||
        state ===
        STATE.FINAL
    ) {

        const pulse =
            Math.sin(
                time * 0.001
            ) *
            0.01;


        ctx.beginPath();


        ctx.ellipse(
            width / 2,
            height / 2,
            155 + pulse * 20,
            88 + pulse * 10,
            -0.15,
            0,
            Math.PI * 2
        );


        ctx.strokeStyle =
            "rgba(230,235,255,0.055)";


        ctx.lineWidth =
            1;


        ctx.stroke();

    }

}


/* =========================================================
   MOUSE
========================================================= */

starCanvas.addEventListener(
    "mousemove",
    event => {

        const rect =
            starCanvas.getBoundingClientRect();


        mouseX =
            event.clientX -
            rect.left;


        mouseY =
            event.clientY -
            rect.top;

    }
);


starCanvas.addEventListener(
    "mouseleave",
    () => {

        mouseX =
            -1000;

        mouseY =
            -1000;

    }
);


/* =========================================================
   CLICK
========================================================= */

starCanvas.addEventListener(
    "click",
    event => {


        /*
           Clicking does absolutely
           nothing while a message is
           being displayed.

           This prevents accidental
           overlapping states.
        */

        if (
            state !==
            STATE.DISCOVER
        ) {

            return;

        }


        const rect =
            starCanvas.getBoundingClientRect();


        const clickX =
            event.clientX -
            rect.left;


        const clickY =
            event.clientY -
            rect.top;


        const target =
            stars[current];


        if (!target) {

            return;

        }


        const dx =
            target.x -
            clickX;


        const dy =
            target.y -
            clickY;


        const distance =
            Math.sqrt(
                dx * dx +
                dy * dy
            );


        if (
            distance <
            52
        ) {

            target.found =
                true;


            revealMessage();

        }

    }
);


/* =========================================================
   REVEAL MESSAGE
========================================================= */

function revealMessage() {

    state =
        STATE.MESSAGE;


    counter.classList.remove(
        "show"
    );


    hint.classList.remove(
        "show"
    );


    messageNumber.textContent =
        String(
            current + 1
        ).padStart(
            2,
            "0"
        );


    messageText.textContent =
        thoughts[current];


    /*
       Only this element is visible
       in the center.
    */

    message.classList.add(
        "show"
    );


    /*
       Give each thought enough time
       to actually be read.
    */

    setTimeout(
        hideMessage,
        3900
    );

}


/* =========================================================
   HIDE MESSAGE
========================================================= */

function hideMessage() {

    message.classList.remove(
        "show"
    );


    setTimeout(
        () => {


            current++;


            updateCounter();


            /*
               Finished all 25.
            */

            if (
                current >= 25
            ) {

                beginFinalReveal();

                return;

            }


            state =
                STATE.DISCOVER;


            counter.classList.add(
                "show"
            );


            hint.classList.add(
                "show"
            );


        },
        900
    );

}


/* =========================================================
   COUNTER
========================================================= */

function updateCounter() {

    counterText.textContent =
        current +
        " / 25";


    counterFill.style.width =
        (
            current /
            25 *
            100
        ) +
        "%";

}


/* =========================================================
   FINAL REVEAL
========================================================= */

function beginFinalReveal() {

    state =
        STATE.GALAXY;


    intro.classList.add(
        "hide"
    );


    counter.classList.remove(
        "show"
    );


    hint.classList.remove(
        "show"
    );


    galaxyProgress =
        0;


    galaxyStarted =
        performance.now();


    /*
       The 25 stars gather
       for 4.5 seconds.
    */

    setTimeout(
        () => {

            state =
                STATE.NAME;


            nameScreen.classList.add(
                "show"
            );

        },
        4600
    );


    /*
       Let his name remain
       on screen for a while.
    */

    setTimeout(
        () => {

            nameScreen.classList.remove(
                "show"
            );


            setTimeout(
                () => {

                    state =
                        STATE.FINAL;


                    finalMessage.classList.add(
                        "show"
                    );


                    replay.classList.add(
                        "show"
                    );

                },
                1100
            );

        },
        8200
    );

}


/* =========================================================
   GALAXY PROGRESS
========================================================= */

function updateGalaxy(
    time
) {

    if (
        state !==
        STATE.GALAXY &&
        state !==
        STATE.NAME &&
        state !==
        STATE.FINAL
    ) {

        return;

    }


    galaxyProgress =
        Math.min(
            (
                time -
                galaxyStarted
            ) /
            4600,
            1
        );

}


/* =========================================================
   REPLAY
========================================================= */

replay.addEventListener(
    "click",
    event => {

        event.stopPropagation();


        state =
            STATE.DISCOVER;


        current =
            0;


        galaxyProgress =
            0;


        message.classList.remove(
            "show"
        );


        nameScreen.classList.remove(
            "show"
        );


        finalMessage.classList.remove(
            "show"
        );


        replay.classList.remove(
            "show"
        );


        intro.classList.remove(
            "hide"
        );


        stars.forEach(
            star => {

                star.found =
                    false;

            }
        );


        updateCounter();


        counter.classList.add(
            "show"
        );


        hint.classList.add(
            "show"
        );

    }
);


/* =========================================================
   ANIMATION LOOP
========================================================= */

function animate(
    time
) {

    drawBackground(
        time
    );


    updateGalaxy(
        time
    );


    drawStars(
        time
    );


    requestAnimationFrame(
        animate
    );

}


/* =========================================================
   START
========================================================= */

resize();


state =
    STATE.DISCOVER;


counter.classList.add(
    "show"
);


hint.classList.add(
    "show"
);


requestAnimationFrame(
    animate
);


</script>

</body>

</html>
"""


components.html(
    html,
    height=700,
    scrolling=False,
)