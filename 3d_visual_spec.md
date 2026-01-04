# Specification Visuelle 3D - Yacht Wireframe/Blueprint

## Objectif
Generer un modele 3D de yacht au style **wireframe/blueprint technique** a partir des parametres extraits de la brochure PDF. Le rendu doit etre professionnel, epure, et permettre une visualisation claire de la silhouette et des caracteristiques du yacht.

---

## 1. Structure boat_visual_params

```json
{
  "model_name": "DOM133",
  "loa_m": 40.92,
  "beam_m": 8.69,
  "draft_m": 2.13,
  "freeboard_m": 2.5,
  "decks": 4,
  "deck_heights": {
    "lower_deck": 0.0,
    "main_deck": 2.5,
    "upper_deck": 5.2,
    "sun_deck": 7.8
  },
  "hull": {
    "type": "displacement",
    "bow_angle_deg": 45,
    "stern_style": "transom",
    "chine_style": "soft"
  },
  "superstructure": {
    "style": "modern_explorer",
    "windshield_rake_deg": 15,
    "flybridge": true,
    "mast_height_m": 12.0
  },
  "features": {
    "aft_pool": true,
    "bow_jacuzzi": true,
    "side_balcony": true,
    "beach_club": true,
    "hardtop": true,
    "tender_garage": true
  },
  "rendering": {
    "style": "wireframe_glow",
    "primary_color": "#00ffff",
    "secondary_color": "#0066cc",
    "background_color": "#0a1628",
    "line_width": 1.5,
    "glow_intensity": 0.8
  }
}
```

---

## 2. Specifications Geometriques

### 2.1 Coque (Hull)

**Profil lateral:**
- Longueur totale: `loa_m`
- Hauteur coque: `draft_m + freeboard_m`
- Proue (bow): angle de `bow_angle_deg` par rapport a l'horizontale
- Poupe (stern): style transom (coupe verticale) ou sugar-scoop (arrondi)

**Vue de dessus:**
- Largeur max (beam) au 1/3 arriere
- Proue effelee (ratio 0.3 de beam a l'avant)
- Poupe largeur 0.9 de beam

**Section transversale:**
- Forme en V a l'avant (deadrise ~20 deg)
- Fond plat progressif vers l'arriere
- Chine douce ou marquee selon `chine_style`

### 2.2 Ponts (Decks)

Chaque pont est defini par:
- Hauteur Z depuis la ligne de flottaison
- Contour (outline) - simplification du plan GA
- Zones fonctionnelles extraites des plans

**Lower Deck (z=0):**
- Cabines equipage, engine room, stockage
- Contour = coque au niveau waterline

**Main Deck (z=deck_heights.main_deck):**
- Salon principal, cuisine, cabines invites
- Beach club a l'arriere si `features.beach_club`
- Contour = beam max, retrait avant

**Upper Deck (z=deck_heights.upper_deck):**
- Wheelhouse, salon exterieur
- Balcons lateraux si `features.side_balcony`
- Contour = 80% beam, centre sur axe

**Sun Deck (z=deck_heights.sun_deck):**
- Jacuzzi avant si `features.bow_jacuzzi`
- Pool arriere si `features.aft_pool`
- Hardtop si `features.hardtop`
- Contour = 60% beam

### 2.3 Superstructure

**Elements a generer:**
- Vitrage wheelhouse (rake angle)
- Mast/antennes
- Escaliers entre ponts (positions standard)
- Garde-corps (railings)

---

## 3. Styles de Rendu

### 3.1 wireframe_glow (Recommande)
```
- Fond: gradient sombre (#0a1628 -> #1a2a48)
- Lignes: cyan lumineux (#00ffff) avec glow
- Epaisseur lignes: 1-2px
- Glow: blur 4px, intensity 0.8
- Vertices visibles: points lumineux aux intersections
- Pas de faces pleines, uniquement edges
```

### 3.2 blueprint
```
- Fond: bleu technique (#1a3a5c)
- Lignes: blanc/bleu clair (#e0f0ff)
- Grille de fond: lignes fines quadrillage
- Cotations: lignes de cote avec valeurs
- Police: monospace technique
- Style: dessin technique 2D projete en 3D
```

### 3.3 solid_with_edges
```
- Faces: blanc casse semi-transparent (opacity 0.3)
- Edges: noir ou bleu fonce
- Ombres: douces, directionnelles
- Plus "realiste" mais garde aspect technique
```

---

## 4. Features Visuelles

### 4.1 Aft Pool
- Position: pont sun deck, 1/4 arriere
- Forme: rectangle arrondi
- Taille: 4m x 2.5m typique
- Rendu: surface eau stylisee (lignes ondulees)

### 4.2 Bow Jacuzzi
- Position: pont sun deck, proue
- Forme: circulaire ou ovale
- Taille: 2.5m diametre
- Rendu: cercles concentriques

### 4.3 Side Balcony
- Position: main deck ou upper deck, flancs
- Forme: plateforme rectangulaire deployable
- Taille: 3m x 1.5m
- Rendu: lignes de garde-corps

### 4.4 Beach Club
- Position: main deck arriere, niveau eau
- Forme: plateforme ouverte
- Elements: marches vers eau, zone lounge
- Rendu: lignes horizontales, ouverture transom

### 4.5 Hardtop
- Position: au-dessus sun deck
- Forme: toit plat ou legerement courbe
- Support: piliers aux angles
- Rendu: surface avec pattern grille

### 4.6 Tender Garage
- Position: lower deck arriere
- Forme: ouverture dans transom
- Rendu: rectangle avec lignes interieures

---

## 5. Labels et Annotations

### 5.1 Labels de zones (overlay 2D)
```
- ENGINE ROOM (lower deck arriere)
- CREW QUARTERS (lower deck avant)
- OWNER SUITE (main deck avant)
- MAIN SALON (main deck centre)
- BEACH CLUB (main deck arriere)
- WHEELHOUSE (upper deck avant)
- AFT POOL (sun deck arriere)
- JACUZZI (sun deck avant)
```

### 5.2 Cotations techniques
```
- LOA: ligne horizontale avec fleches aux extremites
- Beam: ligne transversale au maitre-bau
- Draft: ligne verticale sous flottaison
- Hauteur totale: ligne verticale waterline->sommet
```

### 5.3 Style labels
```css
font-family: 'Roboto Mono', monospace;
font-size: 10px;
color: rgba(255,255,255,0.7);
text-transform: uppercase;
letter-spacing: 1px;
```

---

## 6. Pipeline de Generation

### 6.1 Entrees
1. `boat_params` (depuis PDF parser)
2. `plan_images` (GA plans PNG)
3. `silhouette_profile` (optionnel, depuis image analyzer)

### 6.2 Etapes
1. **Normalisation**: convertir boat_params -> boat_visual_params
2. **Hull generation**: creer mesh coque parametrique
3. **Deck generation**: creer contours ponts
4. **Feature placement**: positionner elements (pool, jacuzzi, etc.)
5. **Superstructure**: generer cabine, vitrage, mast
6. **Edge extraction**: convertir mesh -> wireframe
7. **Material assignment**: appliquer style rendu
8. **Export**: GLB avec materials emissifs

### 6.3 Sorties
- `{boat_id}_wireframe.glb` - modele 3D
- `{boat_id}_preview.png` - rendu 2D pour thumbnail
- `{boat_id}_visual_params.json` - parametres utilises

---

## 7. Integration Three.js

### 7.1 Chargement modele
```typescript
const { scene } = useGLTF(modelUrl);

// Activer bloom pour effet glow
<EffectComposer>
  <Bloom luminanceThreshold={0.2} intensity={0.8} />
</EffectComposer>
```

### 7.2 Materials recommandes
```typescript
// Pour wireframe_glow
const material = new THREE.MeshBasicMaterial({
  color: 0x00ffff,
  wireframe: true,
  transparent: true,
  opacity: 0.9
});

// Ou LineBasicMaterial pour edges
const lineMaterial = new THREE.LineBasicMaterial({
  color: 0x00ffff,
  linewidth: 2
});
```

### 7.3 Post-processing
- UnrealBloomPass pour glow
- Background gradient shader
- Optional: grid helper avec style blueprint

---

## 8. References Visuelles

### 8.1 Style cible
- Wireframe yacht: lignes cyan sur fond sombre
- Blueprint naval: plans techniques avec cotations
- HUD/hologram: style sci-fi epure

### 8.2 Sources d'inspiration
- yachteye.com - photos reference yachts
- Plans GA de chantiers navals
- Rendus wireframe architecturaux
- Interfaces holographiques (films sci-fi)

---

## 9. Criteres de Qualite

### 9.1 Silhouette
- [ ] Proportions correctes (LOA/Beam ratio)
- [ ] Proue reconnaissable
- [ ] Superstructure equilibree
- [ ] Ligne de flottaison visible

### 9.2 Details
- [ ] Ponts distincts et visibles
- [ ] Features positionnees correctement
- [ ] Garde-corps presents
- [ ] Vitrage wheelhouse marque

### 9.3 Rendu
- [ ] Lignes nettes et uniformes
- [ ] Glow homogene (pas de hotspots)
- [ ] Lisibilite a toutes les distances
- [ ] Performance OK (< 50K vertices)

---

## 10. Parametres par Defaut

Si une valeur n'est pas extraite du PDF:

| Parametre | Defaut | Calcul |
|-----------|--------|--------|
| freeboard_m | 2.5 | loa_m * 0.06 |
| deck_heights | auto | 2.5m par pont |
| bow_angle_deg | 45 | - |
| windshield_rake_deg | 15 | - |
| mast_height_m | 12 | loa_m * 0.3 |

---

## 11. Evolution Future

### Phase 2
- Extraction automatique silhouette depuis images brochure
- Detection contours GA pour decks realistes
- Animation: rotation auto, zoom sur features

### Phase 3
- Multi-vues: lateral, dessus, arriere
- Mode comparaison (2 yachts)
- Export PDF technique

### Phase 4
- IA generative pour details
- Textures procedurales
- Rendu photoréaliste optionnel
