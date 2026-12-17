// Editável de motion — monta a composição no After Effects ou no EffectCraft.
// Como abrir: After Effects > Arquivo > Scripts > Executar arquivo de script... (ou EffectCraft > File > Scripts >
// Run Script File...), escolha este arquivo. A pasta "midia" precisa estar ao lado dele (como veio no .zip).
// Depois de rodar, salve o projeto (.aep no After Effects, .ecproj no EffectCraft).
//
// Só o bloco PROJETO muda de um projeto para outro. A biblioteca abaixo dele é fixa e testada: não edite.
// Tempos em segundos. Cores em "#rrggbb". Posições em px da composição. Fontes pelo nome PostScript
// (ex.: "Poppins-Light"); fonte não instalada cai na padrão do programa e o script avisa no fim.
//
// Easing por chave (o 3º item de cada chave): "linear", "suave" (entra e sai devagar), "desacelera"
// (chega devagar nesta chave), "acelera" (sai devagar desta chave), "freio" (desacelera forte, estilo ease-out
// expo). Equivale às curvas do mapa de animação; diferenças pequenas são normais.

var PROJETO = {
    nome: "{TITULO}_{peca}_V1",
    largura: 1080, altura: 1920, duracao: 8, fps: 30,
    fundo: "#0A0A0A",
    motionBlur: true,
    audio: [
        // { arquivo: "midia/narracao.wav", nome: "voz", inicio: 0 },
        // { arquivo: "midia/trilha.wav", nome: "trilha", inicio: 0, volume: [[0, -14], [1.0, -24]] }
    ],
    camadas: [
        // de baixo para cima (a primeira fica no fundo)
        { tipo: "retangulo", nome: "c01-faixa", largura: 1080, altura: 600, raio: 0, cor: "#1E1E1E",
          posicao: [540, 960], inicio: 0, fim: 8,
          chaves: { escala: [[0, [0, 100], "linear"], [0.6, [100, 100], "freio"]] } },
        { tipo: "texto", nome: "c01-headline", texto: "Produtividade\rsem sobrecarga.", fonte: "Inter-Regular",
          tamanho: 110, entrelinha: 120, cor: "#F5F5F5", alinhamento: "esquerda", posicao: [90, 900],
          inicio: 0, fim: 8,
          chaves: { opacidade: [[0.2, 0, "linear"], [0.8, 100, "desacelera"]],
                    posicao: [[0.2, [90, 960], "linear"], [0.8, [90, 900], "freio"]] } }
        // { tipo: "midia", nome: "INS-01_take", arquivo: "midia/INS-01.mp4", posicao: [540, 960], escala: 100,
        //   inicio: 2.3, fim: 4.6, chaves: {} },
        // { tipo: "solido", nome: "flash", cor: "#FFFFFF", inicio: 4.6, fim: 4.8, chaves: { opacidade: [[4.6, 100], [4.8, 0]] } }
    ]
};

// ---------------------------------------------------------------- biblioteca (não editar)
(function () {
    var avisos = [];
    var BASE = (new File($.fileName)).parent;

    function cor(hex) {
        hex = String(hex).replace("#", "");
        return [parseInt(hex.substr(0, 2), 16) / 255, parseInt(hex.substr(2, 2), 16) / 255, parseInt(hex.substr(4, 2), 16) / 255];
    }
    // Importa direto e só avisa se falhar: File.exists não é confiável em todos os programas.
    function importar(rel) {
        try {
            return app.project.importFile(new ImportOptions(new File(BASE.fsName + "/" + rel)));
        } catch (e) {
            avisos.push("não consegui importar " + rel + " (a pasta midia está ao lado do script?)");
            return null;
        }
    }
    var PROPS = {
        posicao: "ADBE Position", escala: "ADBE Scale", rotacao: "ADBE Rotate Z",
        opacidade: "ADBE Opacity", ancora: "ADBE Anchor Point"
    };
    function easeArr(prop, influIn, influOut) {
        var n = 1, t = prop.propertyValueType;
        if (t === PropertyValueType.TwoD) n = 2;
        if (t === PropertyValueType.ThreeD) n = 3;
        var a = [], b = [];
        for (var i = 0; i < n; i++) { a.push(new KeyframeEase(0, influIn)); b.push(new KeyframeEase(0, influOut)); }
        return [a, b];
    }
    function aplicarEase(prop, k, nome) {
        if (!nome || nome === "linear") {
            prop.setInterpolationTypeAtKey(k, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR);
            return;
        }
        var inf = { suave: [33.3, 33.3], desacelera: [75, 33.3], acelera: [33.3, 75], freio: [90, 33.3] }[nome];
        if (!inf) { avisos.push("easing desconhecido: " + nome); return; }
        prop.setInterpolationTypeAtKey(k, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
        var e = easeArr(prop, inf[0], inf[1]);
        prop.setTemporalEaseAtKey(k, e[0], e[1]);
    }
    function chaves(layer, mapa, inicio) {
        if (!mapa) return;
        for (var nome in mapa) {
            if (!mapa.hasOwnProperty(nome)) continue;
            var mn = PROPS[nome];
            if (!mn) { avisos.push(layer.name + ": propriedade desconhecida " + nome); continue; }
            var prop = layer.property("ADBE Transform Group").property(mn);
            var lista = mapa[nome];
            for (var i = 0; i < lista.length; i++) {
                var v = lista[i][1];
                if (nome === "posicao" && layer.threeDLayer === false && v.length === 2) v = [v[0], v[1]];
                var k = prop.addKey(lista[i][0]);
                prop.setValueAtKey(k, v);
            }
            for (var j = 0; j < lista.length; j++) aplicarEase(prop, j + 1, lista[j][2]);
        }
    }
    function tempo(layer, c) {
        if (c.inicio !== undefined) layer.inPoint = c.inicio;
        if (c.fim !== undefined) layer.outPoint = c.fim;
    }
    function texto(comp, c) {
        var l = comp.layers.addText(c.texto);
        var p = l.property("ADBE Text Properties").property("ADBE Text Document");
        var d = p.value;
        d.resetCharStyle();
        d.fontSize = c.tamanho || 60;
        d.fillColor = cor(c.cor || "#FFFFFF");
        if (c.fonte) d.font = c.fonte;
        if (c.entrelinha) { d.autoLeading = false; d.leading = c.entrelinha; }
        d.justification = { esquerda: ParagraphJustification.LEFT_JUSTIFY, centro: ParagraphJustification.CENTER_JUSTIFY,
                            direita: ParagraphJustification.RIGHT_JUSTIFY }[c.alinhamento || "esquerda"];
        p.setValue(d);
        if (c.fonte && p.value.font !== c.fonte) avisos.push("fonte não instalada: " + c.fonte + " (camada " + c.nome + ")");
        return l;
    }
    function retangulo(comp, c) {
        var l = comp.layers.addShape();
        var g = l.property("ADBE Root Vectors Group").addProperty("ADBE Vector Group");
        var v = g.property("ADBE Vectors Group");
        var r = v.addProperty("ADBE Vector Shape - Rect");
        r.property("ADBE Vector Rect Size").setValue([c.largura, c.altura]);
        r.property("ADBE Vector Rect Roundness").setValue(c.raio || 0);
        var f = v.addProperty("ADBE Vector Graphic - Fill");
        f.property("ADBE Vector Fill Color").setValue(cor(c.cor || "#FFFFFF"));
        return l;
    }

    app.beginUndoGroup("Montar " + PROJETO.nome);
    var comp = app.project.items.addComp(PROJETO.nome, PROJETO.largura, PROJETO.altura, 1, PROJETO.duracao, PROJETO.fps);
    comp.bgColor = cor(PROJETO.fundo || "#000000");
    if (PROJETO.motionBlur) comp.motionBlur = true;
    var i, c, l, it;
    for (i = 0; i < PROJETO.audio.length; i++) {
        c = PROJETO.audio[i];
        it = importar(c.arquivo);
        if (!it) continue;
        l = comp.layers.add(it);
        l.name = c.nome || it.name;
        l.startTime = c.inicio || 0;
        if (c.volume) {
            var vol = l.property("ADBE Audio Group").property("ADBE Audio Levels");
            for (var k = 0; k < c.volume.length; k++) vol.setValueAtTime(c.volume[k][0], [c.volume[k][1], c.volume[k][1]]);
        }
    }
    for (i = 0; i < PROJETO.camadas.length; i++) {
        c = PROJETO.camadas[i];
        l = null;
        if (c.tipo === "texto") l = texto(comp, c);
        else if (c.tipo === "retangulo") l = retangulo(comp, c);
        else if (c.tipo === "solido") l = comp.layers.addSolid(cor(c.cor || "#FFFFFF"), c.nome, PROJETO.largura, PROJETO.altura, 1);
        else if (c.tipo === "midia") { it = importar(c.arquivo); if (it) { l = comp.layers.add(it); if (c.inicio) l.startTime = c.inicio; } }
        else avisos.push("tipo desconhecido: " + c.tipo);
        if (!l) continue;
        l.name = c.nome;
        if (c.posicao) l.property("ADBE Transform Group").property("ADBE Position").setValue(c.posicao);
        if (c.escala) l.property("ADBE Transform Group").property("ADBE Scale").setValue([c.escala, c.escala]);
        if (PROJETO.motionBlur && c.tipo !== "solido") l.motionBlur = true;
        tempo(l, c);
        chaves(l, c.chaves, c.inicio || 0);
        l.moveToBeginning();
    }
    comp.openInViewer && comp.openInViewer();
    app.endUndoGroup();
    var msg = "Composição \"" + PROJETO.nome + "\" montada com " + comp.numLayers + " camadas.";
    if (avisos.length) msg += "\n\nAvisos:\n- " + avisos.join("\n- ");
    $.writeln(msg);
    if (typeof alert === "function" && app.isUISupported !== false) { try { alert(msg); } catch (e) {} }
})();
