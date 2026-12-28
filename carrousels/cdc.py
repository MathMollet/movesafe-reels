import build
C = [
 ("dark", """<div class="kicker">Dépôt de garantie · état des lieux</div>
<h1>Un litige ? Il existe une étape <span class="acc">gratuite</span>.</h1>
<p class="sub">La commission départementale de conciliation, en 6 points.</p>"""),
 ("", """<div class="bar"></div>
<h2>Avant le juge, on peut s'asseoir autour d'une table.</h2>
<p>Retenue contestée, état des lieux discuté : la commission de conciliation (CDC) est là pour trouver un accord.</p>"""),
 ("", """<div class="big">1</div>
<h2>Elle traite l'état des lieux et le dépôt de garantie.</h2>
<p>Pour ces deux litiges, la saisir est <span class="acc">facultatif</span>. C'est une possibilité, pas un passage obligé.</p>"""),
 ("", """<div class="big">2</div>
<h2>Le bailleur comme le locataire peuvent la saisir.</h2>
<p>Lettre recommandée avec AR, formulaire papier ou en ligne, à la CDC du département du logement. Avec le bail et les pièces utiles.</p>"""),
 ("", """<div class="big">3</div>
<h2>C'est gratuit, et paritaire.</h2>
<p>Autant de représentants des <span class="acc">bailleurs</span> que des locataires.</p>"""),
 ("", """<div class="big">4</div>
<h2>Convocation au moins 15 jours avant.</h2>
<p>On vient en personne, ou représenté par un mandataire. On peut se faire assister.</p>"""),
 ("", """<div class="big">5</div>
<h2>Une réponse en 2 mois maximum.</h2>
<p>Un accord signé, un accord partiel, ou un avis que chacun peut ensuite montrer au juge.</p>"""),
 ("", """<div class="big">6</div>
<h2>Un accord signé ferme le dossier.</h2>
<p>Ni le bailleur ni le locataire ne peuvent plus saisir le juge <span class="acc">sur les points acceptés</span>.</p>
<p style="font-size:32px;color:#676B75">Source : service-public.fr, fiche F1216 · loi du 6 juillet 1989, art. 20</p>"""),
 ("dark", """<div class="bar"></div>
<h2>Autour de la table, tout se joue sur les deux états des lieux.</h2>
<p>Personne n'a vu le logement le jour de la sortie. Une ligne vague à l'entrée <span class="acc">ne se rattrape pas</span> en séance.</p>
<p>Dans MoveSafe, chaque élément est décrit et photographié, et la sortie se compare à l'entrée.</p>
<div><span class="ask">Enregistrez ce carrousel</span></div>"""),
]
build.page(C, "carrousel-commission-conciliation")
