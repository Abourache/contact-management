from flask import Flask, render_template, redirect, request, url_for, flash
from db_config import get_required_env
from db_utils import *

app = Flask(__name__)
app.secret_key = get_required_env("FLASK_SECRET_KEY")


@app.route('/')
def index():
    contacts = get_all_phone_numbers()
    return render_template('index.html', contacts=contacts)


@app.route('/ajouter_new_categorie', methods=['GET', 'POST'])
def ajouter_new_categorie_route():
    if request.method == 'POST':
        data = {
            'Nom_entreprise': request.form['nom_entreprise'].strip().upper(),
            'Specialisation': request.form['specialisation'].strip() or None
        }
        try:
            add_new_categorie(data)
            flash('new categorie has been created!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f' Error: {e}', 'error')
            return redirect(url_for('ajouter_new_categorie_route'))

    return render_template('ajouter_new_categorie.html')
    



@app.route('/ajouter_contact', methods=['POST'])
def ajouter_contact_route():
    if request.method == 'POST':
        data = {
            'Nom': request.form['nom'].strip(),
            'Prenom': request.form['prenom'].strip(),
            'Tel': request.form['tel'].strip(),
            'Nom_entre': request.form['nom_entre'].strip().upper() or None,
            'Poste': request.form['poste'].strip() or None
        }
        try:
            add_new_contact(data)
            flash('new contact has been added!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f' Error: {e}', 'error')
            return redirect(url_for('ajouter_new_categorie_route'))

    return render_template('ajouter_new_categorie.html')

@app.route('/rechercher_contact', methods=['GET', 'POST'])
def rechercher_contact_route():
    RE_contacts = []
    search_query = ''
    if request.method == 'POST':
        search_query = request.form.get('rechercher', '').strip()
        if search_query:
            RE_contacts = rechercher_contact({'Rechercher': search_query})
            if not RE_contacts:
                flash('No contact found matching your search.', 'error')
        else:
            flash('Enter an ID, first name, or last name to search.', 'error')


    return render_template(
        'rechercher_contact.html',
        RE_contacts=RE_contacts,
        search_query=search_query
    )


@app.route('/modifier_contact', methods=['GET', 'POST'])
def modifier_contact_route():
    contact_id = request.values.get('contact_id')
    old_data = []

    if contact_id:
        matches = rechercher_contact({'Rechercher': contact_id})
        old_data = [
            contact for contact in matches
            if str(contact['contact_id']) == contact_id
        ]

    if request.method == 'POST':
        if not contact_id:
            flash('Contact ID is missing; the contact was not updated.', 'error')
            return redirect(url_for('rechercher_contact_route'))

        data = {
            'Nom': request.form['nom'].strip(),
            'Prenom': request.form['prenom'].strip(),
            'Tel': request.form['tel'].strip(),
            'Nom_entre': request.form['nom_entre'].strip().upper() or None,
            'Poste': request.form['poste'].strip() or None,
            'Specialisation' : request.form['specialisation'].strip() or None
        }
        try:
            update_contact(contact_id, data)
            flash('Contact updated successfully.', 'success')
        except Exception as e:
            flash(f'Error updating contact: {e}', 'error')

        return redirect(url_for('modifier_contact_route', contact_id=contact_id))
    return render_template('modifier_contact.html', old_data=old_data)


@app.route('/delete_contact', methods=['POST'])
def delete_contact_route():
    contact_id = request.values.get('contact_id')
    try:
        if contact_id :
            delete_contact(contact_id)
            flash('contact has been deleted.', 'success')
        else:
            flash('no contact_id found', 'error')
    except Exception as e:
        flash(f'Error deleting contact: {e}', 'error')

    return redirect(url_for('index'))

@app.route('/delete_entreprise', methods=['POST'])
def delete_entreprise_route():
    entreprise_id = request.form.get('entreprise_id')
    if not entreprise_id:
        flash('Entreprise ID is missing; no category was deleted.', 'error')
        return redirect(url_for('gerer_entreprise_route'))

    try:
        delete_entreprise(entreprise_id)
        flash('Category deleted. Its contacts were kept without a category.', 'success')
    except Exception as e:
        flash(f'Error deleting category: {e}', 'error')

    return redirect(url_for('gerer_entreprise_route'))

@app.route('/gerer_entreprise', methods=['GET', 'POST'])
def gerer_entreprise_route():
    companies = get_all_entreprises()
    contacts = get_all_phone_numbers()
    if request.method == 'POST':
        created_data = {
            'Nom_entreprise': request.form['nom_entreprise'].strip().upper(),
            'Specialisation': request.form['specialisation'].strip() or None
        }

        try:
            add_new_categorie(created_data)
            flash('new categorie has been created!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f' Error: {e}', 'error')
            return redirect(url_for('modifier_entreprises.html', companies=companies, contacts=contacts))


    return render_template('gerer_entreprises.html', companies=companies, contacts=contacts)


@app.route('/modifier_entreprises', methods=['POST', 'GET'])
def modifier_entreprises_route():
    contact_id = request.values.get('contact_id')
    updated_data = []
    if contact_id:
        matches = rechercher_contact({'Rechercher': contact_id})
        updated_data = [
            contact for contact in matches
            if str(contact['contact_id']) == contact_id
        ]

    if request.method == 'POST':
        if not contact_id:
            flash('Contact ID is missing; the entreprise was not updated.', 'error')
            return redirect(url_for('gerer_entreprise_route'))

        updated_data = {
            'Nom_entreprise_update': request.form['nom_entre_update'].strip().upper(),
            'Specialisatio_update': request.form['specialisation_update'] or None
        }
        try:
            modifier_entreprises(contact_id, updated_data)
            flash('entreprise has been updated!', 'success')
            return redirect(url_for('gerer_entreprise_route'))
        except Exception as e:
            flash(f' Error: {e}', 'error')
            matches = rechercher_contact({'Rechercher': contact_id})
            updated_data = [
                contact for contact in matches
                if str(contact['contact_id']) == contact_id
            ]

    return render_template('modifier_entreprises.html', updated_data=updated_data)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
