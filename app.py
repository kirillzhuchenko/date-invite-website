from flask import Flask, render_template, request, redirect, url_for, session
from notifier import send_telegram_notification

app = Flask(__name__)
app.secret_key = 'change-this-to-something-secret-in-production'


@app.route('/')
def page1():
    session.clear()
    return render_template('page1.html')


@app.route('/yes')
def page2():
    return render_template('page2.html')


@app.route('/activity', methods=['GET', 'POST'])
def activity():
    if request.method == 'POST':
        choice = request.form.get('activity', '').strip()
        custom = request.form.get('custom_activity', '').strip()

        if not choice:
            return render_template('page3.html', error="Please pick an option first 💕")

        session['activity'] = choice
        session['custom_activity'] = custom

        if choice == 'restaurant':
            return redirect(url_for('restaurant'))
        elif choice == 'cinema':
            return redirect(url_for('cinema'))
        elif choice == 'museum':
            return redirect(url_for('museum'))
        else:
            return redirect(url_for('pick_datetime'))

    return render_template('page3.html')


@app.route('/restaurant', methods=['GET', 'POST'])
def restaurant():
    if request.method == 'POST':
        food = request.form.get('food', '').strip()
        custom_food = request.form.get('custom_food', '').strip()

        if not food:
            return render_template('page4_restaurant.html', error="What are you in the mood for? 🍽️")

        session['food'] = food
        session['custom_food'] = custom_food
        return redirect(url_for('pick_datetime'))

    return render_template('page4_restaurant.html')


@app.route('/cinema', methods=['GET', 'POST'])
def cinema():
    if request.method == 'POST':
        genre = request.form.get('genre', '').strip()

        if not genre:
            return render_template('page4_cinema.html', error="Pick a genre, any genre! 🎬")

        session['genre'] = genre
        return redirect(url_for('pick_datetime'))

    return render_template('page4_cinema.html')


@app.route('/museum', methods=['GET', 'POST'])
def museum():
    if request.method == 'POST':
        museum_name = request.form.get('museum_name', '').strip()
        session['museum_name'] = museum_name if museum_name else 'a museum'
        return redirect(url_for('pick_datetime'))

    return render_template('page4_museum.html')


@app.route('/datetime', methods=['GET', 'POST'])
def pick_datetime():
    if request.method == 'POST':
        date = request.form.get('date', '').strip()
        time = request.form.get('time', '').strip()

        if not date or not time:
            return render_template('page_datetime.html', error="Please pick both a date and a time 🗓️")

        session['date'] = date
        session['time'] = time
        return redirect(url_for('final'))

    return render_template('page_datetime.html')


@app.route('/final')
def final():
    activity = session.get('activity', 'something fun')

    if activity == 'restaurant':
        food = session.get('food', '')
        if food == 'something else':
            food = session.get('custom_food', 'something special')
        activity_desc = f"to a restaurant for {food}"
        activity_icon = '🍽️'

    elif activity == 'walk':
        activity_desc = "for a romantic walk"
        activity_icon = '🌿'

    elif activity == 'ice-skating':
        activity_desc = "ice-skating"
        activity_icon = '⛸️'

    elif activity == 'cinema':
        genre = session.get('genre', 'a great')
        activity_desc = f"to the cinema to watch a {genre} movie"
        activity_icon = '🎬'

    elif activity == 'museum':
        museum_name = session.get('museum_name', 'a museum')
        activity_desc = f"to {museum_name}"
        activity_icon = '🏛️'

    elif activity == 'something else':
        custom = session.get('custom_activity', 'somewhere special')
        activity_desc = f"to {custom}" if custom else "somewhere special"
        activity_icon = '✨'

    else:
        activity_desc = "somewhere special"
        activity_icon = '💫'

    date = session.get('date', '')
    time = session.get('time', '')

    # Send Telegram notification (only once using session flag)
    if not session.get('notification_sent'):
        message = (
            f"💌 Date Invitation Response!\n\n"
            f"She said YES! 🎉\n"
            f"━━━━━━━━━━━━━━━━\n"
            f"Activity: {activity_desc}\n"
            f"📅 Date: {date}\n"
            f"🕐 Time: {time}\n"
            f"━━━━━━━━━━━━━━━━\n"
            f"Time to plan the perfect date! 🌹"
        )
        send_telegram_notification(message)
        session['notification_sent'] = True

    return render_template('page5.html',
                           activity_desc=activity_desc,
                           activity_icon=activity_icon,
                           date=date,
                           time=time)


if __name__ == '__main__':
    app.run(debug=True)