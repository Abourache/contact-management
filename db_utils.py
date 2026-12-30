from db_config import get_connection

def get_all_phone_numbers():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT 
                    c.contact_id,
                    c.nom,
                    c.prenom,
                    c.tel,
                    c.position,
                    e.nom_entreprise,
                    e.specialisation
                FROM Contacts AS c
                LEFT JOIN Entreprises AS e
                    ON c.entreprise_id = e.entreprise_id
                ORDER BY e.nom_entreprise;

            """)
            return cursor.fetchall()
    finally:
        conn.close()



def add_new_categorie(data):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            sql = """
                INSERT INTO entreprises
                (nom_entreprise, specialisation)
                VALUES (%s, %s)
            """
            cursor.execute(sql, (
                data.get("Nom_entreprise"),
                data.get("Specialisation")
            ))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()


def add_new_contact(data):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            company_name = data.get('Nom_entre')
            entreprise_id = None
            if company_name:
                cursor.execute(
                    "SELECT entreprise_id FROM entreprises WHERE nom_entreprise = %s",
                    (company_name,)
                )
                entreprise = cursor.fetchone()
                if entreprise is None:
                    raise ValueError(f"Company '{company_name}' does not exist.")
                entreprise_id = entreprise['entreprise_id']

            sql = """
                INSERT INTO contacts
                (nom, prenom, tel, entreprise_id, position)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(sql, (
                data.get('Nom'),
                data.get('Prenom'),
                data.get('Tel'),
                entreprise_id,
                data.get('Poste')
            ))
            conn.commit()
            return cursor.lastrowid
    finally:
        conn.close()

def get_all_entreprises():
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT entreprise_id, nom_entreprise FROM entreprises
            """)
            return cursor.fetchall()
    finally:
        conn.close()

def delete_entreprise(entreprise_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute(
                "UPDATE contacts SET entreprise_id = NULL WHERE entreprise_id = %s",
                (entreprise_id,)
            )
            cursor.execute(
                "DELETE FROM entreprises WHERE entreprise_id = %s",
                (entreprise_id,)
            )
            if cursor.rowcount == 0:
                raise ValueError('Entreprise not found.')
            conn.commit()
            return True
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def rechercher_contact(data):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            search = data.get('Rechercher', "").strip()
            pattern = f"%{search}%"

            cursor.execute("""
                SELECT
                    c.contact_id,
                    c.nom,
                    c.prenom,
                    c.tel,
                    c.position,
                    e.nom_entreprise,
                    e.specialisation
                FROM Contacts AS c
                LEFT JOIN Entreprises AS e
                    ON c.entreprise_id = e.entreprise_id
                WHERE CAST(c.contact_id AS CHAR) LIKE %s
                    OR c.nom LIKE %s
                    OR c.prenom LIKE %s
                ORDER BY c.nom;
            """, (pattern, pattern, pattern))
            return cursor.fetchall()
    finally:
        conn.close()

def update_contact(contact_id, data):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            nouveau_nom = data.get('Nom', "")
            nouveau_prenom = data.get('Prenom', "")
            nouveau_tel = data.get('Tel', "")
            nouveau_nom_entre = data.get('Nom_entre', "")
            nouveau_poste = data.get('Poste', "")
            nouvelle_specialisation = data.get('Specialisation', "")
            cursor.execute("""
                UPDATE contacts as c
                LEFT JOIN Entreprises as e ON c.entreprise_id = e.entreprise_id
                SET
                c.nom = %s,
                c.prenom = %s,
                c.tel = %s,
                c.position = %s,
                e.nom_entreprise = %s,
                e.specialisation = %s
                WHERE c.contact_id = %s
            """, (
                nouveau_nom,
                nouveau_prenom,
                nouveau_tel,
                nouveau_poste,
                nouveau_nom_entre,
                nouvelle_specialisation,
                contact_id
            ))
            conn.commit()
            return True
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def delete_contact(contact_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                DELETE FROM contacts WHERE contact_id = %s
            """,(contact_id,))
            conn.commit()
            return True
    finally:
        conn.close()

def modifier_entreprises(contact_id, updated_data):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            nouveau_nom_entre = updated_data.get('Nom_entreprise_update')
            nouveau_specialisation = updated_data.get('Specialisatio_update')
            cursor.execute("""
                UPDATE entreprises AS e
                JOIN contacts AS c ON c.entreprise_id = e.entreprise_id
                SET e.nom_entreprise = %s, e.specialisation = %s
                WHERE c.contact_id = %s
            """, (nouveau_nom_entre, nouveau_specialisation ,contact_id))
            conn.commit()
            return True
    finally:
        conn.close()


