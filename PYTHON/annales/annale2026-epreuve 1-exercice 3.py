#34
# Les cléslés primaires et clés étrangères des tables sont :
# pour Informaticiennes: clé primaire id, clés étrangères id_domaine (référence id de la table Domaines) et id_université (référence id de la table Universités)
# pour Domaines : clé primaire id
# pour Universités: clé primaire id

#35
#insert into Informaticiennes Informaticiennes(nom, date_naissance,nationalité,biographie,id_domaine,id_université) VALUES ('Barbara Liskov', '1939', 'américaine',  'Barbara Liskov, née le 7 Novembre
# 1939, connue pour ses contributions fondamentales aux langages de programmation, à la méthodologie de la programmation et aux systèmes distribués, son domaine de recherche étant la
# programmation et le logiciel, sachant qu’elle travaille pour le MIT', select 1 from Domaines where nom like '%programmation%' and nom like '%logiciel%', select 1 from Universités where nom = 'MIT')