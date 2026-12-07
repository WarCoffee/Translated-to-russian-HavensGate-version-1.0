# Heaven's Gate by etherane
# Version 1.0

# Character list


define c = Character("Чарльз")
define h = Character("Генриетта")
define v = Character("Винсент")
define a = Character("Одноклассник А")
define b = Character("Одноклассник Б")
define u = Character("???")
define x = Character("Ребенок")
define f = Character("Феликс Хонникер это доктор")
define e = Character("Беннет это его дружбан")
define r = Character("Фрей")
define s = Character("Шарлотта")
define m = Character("Мама")
define y = Character("Доктор")

define narrator = Character(None, kind=nvl, what_color="#fff")
define narrator2 = Character(None, kind=adv, what_color="#404040")

# Game script

label start:

scene logo
$ renpy.pause(3.0)

scene intro1
with fade
pause .7
scene intro2
pause .7
scene intro3
pause .5
scene intro4
pause .5
scene intro3
pause .5
scene intro4
pause .5
scene intro3
pause .5
scene intro4
pause .5
scene intro3
pause .5
scene intro4
pause .5

scene bg black
with dissolve

scene title
with fade
$ renpy.pause(3.0)

# [Kindergarten] Ants

scene 1
with fade
$ renpy.pause(3.0)
scene bg kindergarten3
with dissolve

narrator2 "Винсент Феннелл наблюдает за вереницей маленьких муравьёв,
и его взгляд остаётся равнодушным."

narrator2 "Я подхожу к нему из любопытства."

show kcharles curious
c "О. Крылатые муравьи. Это редкость."
show kvincent staring at left
v "Они такие маленькие."
c "Это хорошо. Букашки противные."
v "Смотри."
hide kcharles curious
narrator2 "Он поднимается с колен и подходит ближе к муравьиной дорожке."

show kvincent smiling at center
v "Мы для них, должно быть, как боги, как думаешь?"
hide kvincent smiling

show ants1 at appeartop

narrator2 "С этими словами Винсент берёт одного муравья."

show ants2 at appearbottom

v "Всего один рывок, и..."

narrator2 "Крылышко отрывается с пугающей лёгкостью."

hide ants1
hide ants2

show kcharles scared at center
c "Прекрати! Отпусти его!"
show kvincent thoughtful at left
v "Чего ты так расстроился?"
show kcharles sad
c "...если мы больше, это не значит, что можно делать им больно."
v "Хмм. Но это же просто букашка."
c "..."
c "Мама говорит, что даже самые маленькие жизни важны."
v "А моя мама говорит, что букашки раздражают."
show kcharles scared
c "..."
c "Если ты не п-перестанешь, я расскажу воспитательницам."
show kvincent staring
v "..."
hide kvincent staring
narrator2 "Мальчик просто поднимается и уходит."
show kcharles sad
c "Что с ним такое..."
hide kcharles sad
narrator2 "С того дня я решаю, что Винсент Феннелл мне совсем не нравится."


# [Kindergarten] Tazos

scene 2
with dissolve
$ renpy.pause(3.0)
scene bg kindergarten
with dissolve

narrator2 "Обеденный перерыв."

narrator2 "Все обмениваются наклейками и копят тазо — недавнее увлечение среди детей."

narrator2 "Винсента окружили дети, восхищённо разглядывающие его коллекцию."

x "О! Вот эта супер-редкая!"
x "Где ты её достал?"
show kvincent emotionless at center
v "Она была в моих чипсах."
x "Везёт!"
v "Ты... хочешь её?"
x "!!!"
x "Можно мне её?!"
x "Но... мне нечего тебе предложить взамен."
v "Я не против."
x "Тогда выбери любую, которой у тебя нет!"
x "Обменяйся и со мной тоже!"
x "И со мной!"
hide kvincent emotionless
show kcharles turnaway
x "На что ты смотришь, Чарли?"
x "Хочешь тоже обменяться?"
c "А... нет. Мама говорит, что чипсы вредны для здоровья."
hide kcharles turnaway
x "Ску-у-учно!"
x "Винсент, смотри! У меня есть голографические!"

narrator2 "Тьфу."
narrator2 "Что в нём такого особенного?"
narrator2 "У него же только пачка тазо."

narrator2 "Погружённый в мысли, я спотыкаюсь и роняю коробку с классной черепахой, которую нёс."
narrator2 "Воспитательницы кричат на меня и на полчаса ставят в угол."
narrator2 "Я виню в этом тоже Винсента."

# [Kindergarten] At home

scene 3
with dissolve
$ renpy.pause(3.0)
scene bg oldflat
with dissolve

narrator2 "Когда мне пять, мы переезжаем в квартиру, кишащую тараканами, а на балконе живут голуби."
narrator2 "«Почему здесь так грязно, мама?» — спрашиваю я."
narrator2 "«Тот, кто жил здесь раньше, был не слишком опрятным», — отвечает Мать."
narrator2 "«Я хочу домой, — говорю я ей. — Зачем нам было уезжать?»"
narrator2 "«Мы пробудем здесь недолго, милый», — говорит Мать, и мне хочется ей верить."
narrator2 "От окружающей грязи кожа покрывается мурашками."
narrator2 "Позже я подслушиваю разговор соседей и узнаю, что прежний хозяин был наркоманом."
narrator2 "Умер от передозировки, говорят они."

scene bg black
with dissolve

narrator2 "Когда я повышаю голос, Мать велит мне замолчать."
narrator2 "Когда я хожу по дому, Мать говорит, что мои шаги слишком громкие."
narrator2 "Когда я радуюсь, Мать отчитывает меня за плохое поведение."

scene bg oldflat
with dissolve

narrator2 "Однажды вечером у неё случается срыв из-за неразобранной одежды в ящиках."
narrator2 "Мы нормально разговариваем, а в следующий миг дом наполняется криками и звуками того, как мою одежду яростно швыряют на пол."
narrator2 "Наверное, она злится на что-то другое, но я слишком мал, чтобы это понять."
narrator2 "Я извиняюсь снова и снова, обещая, что больше так не буду, будто совершил тяжкий грех."

narrator2 "{i}Прости, Мать.{/i}"

narrator2 "Я всё исправлю."

narrator2 "Я не стану обузой."


# [Kindergarten] Concert

scene 4
with dissolve
$ renpy.pause(3.0)
scene bg concert
with dissolve

show concert1 at appearbottomleft
with dissolve

narrator2 "Мы устраиваем концерт в честь осени."
narrator2 "Наши воспитательницы одеты в платья с пришитыми бумажными кленовыми листьями."
narrator2 "Я громко читаю стихотворение, стараясь не сбиться на полпути."
narrator2 "В нём четыре строчки."
narrator2 "Я так волнуюсь, что голос звучит слишком тихо,
хотя я рассказываю его безупречно."

show concert2 at appeartopright
with dissolve
narrator2 "Винсенту достались шесть строчек."
narrator2 "Наверное, воспитательницы считают его самым умным в группе."
narrator2 "Чёрт возьми, он даже ходит в шахматный кружок."
narrator2 "Винсент читает стихотворение монотонным голосом, будто ему всё равно."

hide concert1
hide concert2

scene bg kindergarten4
with dissolve

show nobodycomes1 at appeartopright2
with dissolve

show nobodycomes2 at appearbottomleft2
with dissolve

narrator2 "Винсента почти всегда забирают родители последним."
narrator2 "Иногда за ним вообще никто не приходит, и он просто идёт домой один."

narrator2 "Я рассказываю об этом маме, и она совершенно выходит из себя."
narrator2 "«Как ребёнок может идти домой один?!» — восклицает она в шоке."
narrator2 "«О чём думают его родители?»"
narrator2 "Я не знаю, что на это ответить."


# [Kindergarten] Valentines

scene 5
with dissolve
$ renpy.pause(3.0)
scene bg infirmary
with dissolve

narrator2 "День святого Валентина."
narrator2 "Всем на обед дают мандарины и киндер-сюрпризы."
show sick2 at appeartop2
narrator2 "Мне становится плохо, и меня рвёт на праздничную рубашку."
narrator2 "Она мне всё равно не очень нравилась. А вот маме — да."
narrator2 "Винсент тоже в медпункте."
show sick1 at appearbottom2
narrator2 "Он споткнулся и содрал колено."
narrator2 "Медсестра рисует на нём сеточку зелёнкой."
narrator2 "Ссадина выглядит серьёзной, но он даже не морщится, его взгляд остаётся пустым."
narrator2 "Неужели ему не больно?"
narrator2 "Может, он на самом деле робот?"
narrator2 "Я хочу спросить его об этом, но голова болит слишком сильно, так что я игнорирую его."
narrator2 "Всё, чего я хочу, — это домой, смотреть мультики в постели."
hide sick2
hide sick1
narrator2 "К счастью, мама быстро приходит мне на выручку."
narrator2 "После этого я сижу дома целую неделю."

# [Kindergarten] End

scene 6
with dissolve
$ renpy.pause(3.0)
scene bg black
with dissolve

narrator2 "Время летит быстро."

narrator2 "Мой выпускной альбом из детского сада полон фотографий других детей, бегающих вокруг,
и одного крупного снимка меня в каком-то средневековом костюме с фотосессии."
narrator2 "Это мой любимый снимок, но я никогда в этом не признаюсь."

narrator2 "Я едва сдерживаю волнение перед первым школьным днём."

narrator2 "Винсент идёт в другую школу, но это неважно."
narrator2 "Он мне всё равно не очень нравился."

# [Elementary] Bored

scene 7
with dissolve
$ renpy.pause(3.0)
scene bg classroom
with dissolve

narrator2 "В начальной школе скучно."

narrator2 "Я решаю все задачи в рабочей тетради по математике за один вечер,
и в итоге умираю от скуки на настоящих уроках."

narrator2 "Разве нет способа сделать это быстрее?"

narrator2 "С течением школьных дней я так воодушевляюсь своими интеллектуальными способностями, что указываю другим на их ошибки каждый раз, когда их замечаю."

narrator2 "Девочке, сидящей рядом, моя компания, похоже, нравится — в основном потому, что она списывает мои ответы на контрольных."
narrator2 "Тем временем я нахожу новый способ заводить друзей."
narrator2 "Нужно всего лишь покупать им еду или делиться своей."
narrator2 "Тогда все соберутся вокруг тебя, радуясь бесплатным сладостям."
narrator2 "Я трачу все карманные деньги на перекусы, и всё равно на физкультуре меня выбирают последним."

show alone at appearcenter
with dissolve

narrator2 "Мне требуется время и избиение после уроков, чтобы научиться не совать нос в чужие дела."
narrator2 "Не моя вина, что люди списывают на контрольных."
narrator2 "Я просто поступаю правильно."

narrator2 "По крайней мере, я так думаю."

narrator2 "Оказывается, стукачей люди не любят."
narrator2 "Как и ответственных или правильных."
narrator2 "Пока я стараюсь изо всех сил не быть обузой, они изо всех сил создают проблемы."
narrator2 "Кажется, до меня это дойдёт не сразу."

scene bg black
with dissolve

narrator2 "С годами я учусь держать рот на замке."
narrator2 "Из умеренно разговорчивого ребёнка я превращаюсь в настоящее классное привидение."

narrator2 "К концу четвёртого класса все по-прежнему зовут меня по фамилии."


# [Middle school] Reunion

scene 8
with dissolve
$ renpy.pause(3.0)
scene bg corridor
with dissolve

show reunion1 at appearbottomleft
with dissolve

narrator2 "В средней школе мы снова встречаемся."

show reunion2 at appeartopright
with dissolve

narrator2 "Винсент выглядит более хрупким, чем я его помнил."
narrator2 "Возможно, это я просто вырос."

narrator2 "Когда он меня видит, он улыбается."
narrator2 "Впрочем, он улыбается всем."

narrator2 "Привычное неизменное пустое выражение, которое было у него в детском саду, исчезло с его лица,
сменившись маской."
narrator2 "Это тревожит."

scene bg black
with dissolve

narrator2 "Я не улыбаюсь в ответ."

scene bg classroom
with dissolve

narrator2 "Каким-то образом мы оказываемся в одной группе для классного проекта."
narrator2 "К тому времени, как я собрался с духом попросить кого-нибудь взять меня к себе, все остальные уже нашли напарников."
narrator2 "Но в его группе было свободное место."

narrator2 "Двое других детей хотят лишь лёгких оценок, так что по-настоящему работаем только мы двое."
narrator2 "С Винсентом... на удивление приятно работать."
narrator2 "Он хороший командный игрок, очень внимательный и выкладывается по полной, чтобы выполнить задание."
narrator2 "Полная противоположность большинства детей."
narrator2 "Впервые за долгое время мне нравится работать в группе."

call phone_start from _call_phone_start
call message_start("System notification", "1 входящее сообщение от: Чарльз") from _call_message_start
call message_img("Charles", "вот, отправляю файлы презентации", "images/charlesicon.png") from _call_message_img
call message_img("Vincent", "Отличная работа!", "images/vincenticon.png") from _call_message_img_1
call message_img("Vincent", "Давай завтра выложимся по максимуму.", "images/vincenticon.png") from _call_message_img_2
call phone_end from _call_phone_end

narrator2 "{i}Он... он благодарен за мои старания!{/i}"
narrator2 "Должно быть, это впервые за пять лет в школе."
narrator2 "Я так растроган, что ставлю его имя первым на титульном слайде проекта."


scene bg classroom presentations
with dissolve

show presentation at appearcenter

narrator2 "День защиты проектов."
narrator2 "У Винсента, которого выбрали представителем нашей группы, чёткий, сильный голос."
narrator2 "В отличие от меня: я так нервничаю, что запинаюсь на каждом слове, вызывая хихиканье одноклассников."
narrator2 "Я ненавижу себя за это."
narrator2 "Тем не менее наша группа получает высшие оценки."

narrator2 "«Может, командная работа не так уж плоха», — ловлю я себя на мысли."

# [Middle school] P.E

scene 9
with dissolve
$ renpy.pause(3.0)
scene bg track
with dissolve

show faint at appeartopright
with dissolve

show run at appearbottomleft
with dissolve

narrator2 "Винсент теряет сознание на одном из наших уроков физкультуры."
narrator2 "Раньше я особо не замечал, но у него действительно худшая выносливость в классе."
narrator2 "Хотя я проваливаю все тесты на скорость, длинные дистанции я выдерживаю нормально."
narrator2 "А он выглядит совершенно измотанным уже после нескольких кругов."

narrator2 "Подслушав один из разговоров учителей, я узнаю, что у Винсента проблемы со здоровьем."

scene bg childrenlaughing
with dissolve

a "Ого, Феннелл опять не бегает."
b "Я слышал, у него слабое сердце!"
b "Или это была анемия?"
a "Он лучший ученик в классе."
a "Может, он слишком себя нагружает?"
b "Такие люди долго не живут."
b "Мой дядя умер от инсульта."
a "Серьёзно?!"

c "..."

narrator2 "Винсент? {i}Умрёт{/i}?"
narrator2 "Раньше такая возможность мне и в голову не приходила."
narrator2 "Может, дети вообще не задумываются глубоко о жизни и смерти."

scene bg connection
with dissolve

narrator2 "Я смотрю на него: он сидит на скамейке рядом с учителем и наблюдает, как мы бегаем."
narrator2 "Мы на самом деле никогда не разговариваем."
narrator2 "Но я наблюдаю за ним уже некоторое время."
narrator2 "Поэтому мне кажется, что между нами есть связь."

pause 1

# [Middle school] Henrietta

scene 10
with dissolve
$ renpy.pause(3.0)
scene bg classroom
with dissolve

narrator2 "Я часто вызываюсь остаться на дежурство по классу."
show bullied at center
narrator2 "Генриетту Уорхол заставляют остаться."
narrator2 "Другие девочки называют её «вонючкой» и «бурёнкой» и заставляют делать за них работу."
hide bullied
narrator2 "Вот и сейчас она без всякого энтузиазма оттирает грязную парту мокрой тряпкой."
show mcharles worry at center
c "Тебе нужно взять моющее средство, чтобы это оттереть."
hide mcharles worry
show manri unimpressed at center
h "...не указывай мне, что делать, Эйлер."
show manri defensive at center
h "И вообще, что ты здесь делаешь?"
h "Сегодня не твоя очередь убирать."
hide manri defensive
show mcharles smiling2 at center
c "Я люблю убираться."
hide mcharles smiling2
narrator2 "Точнее, я просто никому не могу это доверить."
narrator2 "Все слишком неряшливы и ленивы, чтобы как следует протереть пыль."
narrator2 "От одной мысли о том, чтобы сидеть за грязной партой, кожа покрывается мурашками."

show manri unimpressed at center
h "Чудик."
hide manri unimpressed
show mcharles smiling2 at center
c "Можешь идти домой, я всё равно собирался остаться после уроков."
hide mcharles smiling2

narrator2 "Через два часа у меня урок фортепиано."
narrator2 "Как раз хватит времени, чтобы убраться и сделать уроки."

show manri unimpressed at center
h "Нет, я останусь."
show manri cautious at center
h "Они ждут снаружи."
h "...если уйду слишком рано, они могут решить, что я отлыниваю."
hide manri cautious
narrator2 "Чёрт, всё сложно."

show mcharles quiet at center
c "...ладно."
hide mcharles quiet

narrator2 "Мы убираемся в тишине."
narrator2 "Я не знаю, о чём с ней говорить."
narrator2 "Генриетта, похоже, тоже не настроена обсуждать домашнее задание."

show mcharles quiet at right
c "Генриетта?"
show manri cautious at left
h "Да?"
show mcharles smiling1
c "Дай руку."
show manri unimpressed
h "?"
show candy at appearcenter2
with dissolve
narrator2 "Я кладу ей в ладонь конфету."
show mcharles smiling2
c "Держи. Хорошо поработала сегодня."

narrator2 "Привычка носить с собой сладости у меня так и осталась."
narrator2 "Можно хотя бы с их помощью попытаться заслужить расположение Уорхол."
narrator2 "Генриетта странно молчит."

show manri cautious
h "С ней ведь всё в порядке?"
show mcharles smiling3
c "Если только ты не любишь вкус барбариса."
show manri unimpressed
h "А."
h "..."
show manri defensive
h "Спасибо."
show mcharles smiling2
c "Пожалуйста."
hide manri defensive
hide mcharles smiling2
hide candy

narrator2 "Генриетта неловко выходит из класса, не сказав даже «до свидания»."
narrator2 "Через несколько недель мы иногда начинаем разговаривать на обеденных перерывах."
narrator2 "Другие девочки за это насмехаются над ней и дразнят её, но Генриетта учится огрызаться."
narrator2 "Возможно, она увереннее в себе, когда чувствует себя менее одинокой."

call phone_start from _call_phone_start_1
call message_start("System notification", "3 входящих сообщения от: Анри") from _call_message_start_1
call message_img("Anri", "так, слушай сюда, эйлер", "images/anriicon.png") from _call_message_img_3
call message_img("Anri", "мы избавим тебя от прыщей", "images/anriicon.png") from _call_message_img_4
call message_img("Anri", "я пришлю тебе список средств по уходу за кожей и продуктов, которых надо избегать", "images/anriicon.png") from _call_message_img_5
call message_img("Charles", "но мам!", "images/charlesicon.png") from _call_message_img_6
call message_img("Anri", "никаких но", "images/anriicon.png") from _call_message_img_7
call message_img("Anri", "для чистюли ты на удивление ненавидишь заботиться о себе", "images/anriicon.png") from _call_message_img_8
call phone_end from _call_phone_end_1

# [Middle school] Mother

scene 11
with dissolve
$ renpy.pause(3.0)
scene bg black
with dissolve

narrator2 "Мать никогда ничего не рассказывает мне о своём прошлом или об Отце, а я не спрашиваю."
narrator2 "Это то, о чём мы никогда не говорим."
narrator2 "Всё, что я могу, — слушать, как она иногда плачет по ночам, и молчать об этом утром."
narrator2 "Она держится хорошо, но я не могу не волноваться, что однажды она споткнётся, упадёт и больше не встанет."
narrator2 "От этой мысли у меня зудят руки, и я провожу десять минут в ванной, пытаясь это смыть."

narrator2 "Я хочу вырасти и стать тем, на кого она сможет положиться."

# [Interlude] Alone

scene 12
with dissolve
$ renpy.pause(3.0)
scene bg mindlibrary
with pixellate

narrator2 "В Библиотеке Разума тихо."
narrator2 "Я сгорбилась над рабочей тетрадью по языку, пытаясь заполнить пропуски, но все буквы выходят перепутанными."
narrator2 "Я пишу их снова и снова, пока страницы не заполняются неразборчивыми каракулями."
narrator2 "Фрей заглядывает мне через плечо, будто ничего не происходит."

show frei neutral at left
r "Опять делаете чужую домашнюю работу, мисс Уилтшир?"
r "Вы ведь знаете, что вы не обязаны этого делать?"
show charlotte sad at right
s "..."
show charlotte smile
s "Это для подруги."
show frei amused
r "А, так вот почему вы не смогли им отказать?"
r "Потому что они сказали, что вы «друзья»?"
show charlotte sad
s "Разве было так плохо им поверить, Фрей?"
show frei smile
r "Нет. Конечно, нет."
r "Мисс Уилтшир ведь очень искренняя девушка."
show frei laugh
r "Слишком доверчивая для собственного блага."
show charlotte shock
s "...!"
show frei amused
r "Видите ли, то, чем воспользовалась ваша так называемая «подруга», — это ключевое слово."
r "«Пароль», который ничего не значит."
show charlotte sad
r "Вы услышали его и тут же подумали о том смысле, который вкладываете в него сами."
r "Вы, возможно, решили, что другой человек имел в виду: «Я хочу помочь тебе и понять тебя», но на самом деле он имел в виду: «Я хочу использовать тебя для своих нужд»."
r "Конечно, они могли бы быть с вами честными, но стали бы вы делать это для них, если бы знали правду?"
s "..."
show frei laugh
r "Верно?"
show frei neutral
r "Но это не делает их злодеями как таковыми."
show frei smile
r "Если бы они были главными героями, уверен, зрители поняли бы ход их мыслей."

narrator2 "Фрей проводит пальцем по искорёженному предложению и останавливается на точке."

show frei amused
r "Истинное зло кроется в запутанных словах, мисс Уилтшир."
r "Запомните это."

narrator2 "Я рассеянно смотрю на испорченную тетрадь."

show charlotte sad
s "И всё же..."
s "Если я не буду делать, как они говорят, я останусь совсем одна."
show charlotte smile
s "Всё равно ни на что другое я не гожусь."
show charlotte sad
narrator2 "Фрей кладёт голову мне на плечо, но у меня не осталось сил его отпихнуть."

show frei neutral
r "Вы знаете, что это неправда, мисс Уилтшир."
show frei smile
r "Вам просто хочется, чтобы кто-то помог вам почувствовать себя лучше."
show frei amused
r "Даже если этот кто-то вам неприятен."
show frei smile
r "Но не волнуйтесь."
r "Я зна-а-аю все слова, которые вы хотите услышать."
show frei amused
r "Вам может казаться, что вы никогда не делаете достаточно..."
r "Но на самом деле вы всегда стараетесь изо всех сил, не так ли?"


# [High school] School trip

scene 13
with pixellate
$ renpy.pause(3.0)
scene bg bus
with dissolve

narrator2 "В первый год старшей школы мы едем на школьную экскурсию."

narrator2 "Мне не с кем договариваться сидеть рядом,
так что сейчас у меня три варианта."
narrator2 "А: Сидеть с учителем."
narrator2 "Б: Сидеть с одним из классных хулиганов."
narrator2 "В: Подойти к мистеру Феннеллу, у которого рядом как раз есть свободное место."
narrator2 "Я решаю, что последнее — наименьшее из зол."

show charles neutral at right
c "Не возражаешь, если я сяду здесь?"
show vincent smile1 at left
v "Нисколько."
show charles smile
c "Спасибо."
show charles neutral
c "О. Теперь я понимаю, что это переднее сиденье."
c "Мне не стоило его занимать."
show vincent smile2
v "Можешь просто поменяться с кем-нибудь, кого укачивает."
show vincent smile3
v "Я, например, не могу сидеть сзади. У меня всегда кружится голова."
show charles sigh1
c "Не повезло тебе."
hide charles sigh1
hide vincent smile3
narrator2 "Винсент сухо смеётся. Его смех не достигает глаз."
narrator2 "Чёрт."
narrator2 "Я только что провалил наш второй неформальный разговор."
narrator2 "К тому времени, как я собираюсь с мыслями, Винсент давно спит."

show busv at appearbottomleft2
with dissolve
show busc at appeartopright2
with dissolve

narrator2 "Его голова через небольшие промежутки времени стукается об окно автобуса."
narrator2 "Я достаю свой MP3-плеер, но через несколько минут все решают смотреть боевик."
narrator2 "Громкий звук, похоже, не беспокоит Винсента, который спит в берушах."
narrator2 "Мне стоило тоже взять."
narrator2 "В итоге я смотрю фильм и теряю счёт времени."

scene bg hostel night
with wiperight

narrator2 "К тому времени, как мы прибываем в отель, уже за полночь."
narrator2 "Мне достаётся номер с тремя парнями, которые не возражают, что я сбегу от них ночью. Успех."
narrator2 "В лучшем случае они напьются и будут играть в карты в чьём-нибудь чужом номере до рассвета, а в худшем один из них притащил наркотики.
А может, и то и другое."
narrator2 "Мы поднимаемся по лестнице и открываем наш номер."
narrator2 "Там есть кровать и душ, так что всё идеально."
narrator2 "Мои одноклассники уходят из номера, как только заканчивают распаковываться."
narrator2 "Как и ожидалось, меня они никуда не зовут."
narrator2 "Рад, что они знают: я ненавижу веселиться."

narrator2 "Полночи я провожу, зарисовывая идеи для комиксов, которые, возможно, когда-нибудь нарисую."
narrator2 "Все они кажутся мне уже виденными."

scene bg cafeteria
with dissolve

narrator2 "Утром я излучаю свет свежести."
narrator2 "Я люблю вставать рано."
narrator2 "В гостиничной столовой мёртвая тишина, как на кладбище."
narrator2 "Из моих одноклассников здесь только несколько девочек и Винсент."
narrator2 "Я решаю плюхнуться на место рядом с ним."

show charles smile at left
c "Доброе утро."
show vincent smile1 at right
v "Доброе утро. Я не видел тебя вчера вечером."
show charles smile2
c "Высыпался для красоты."
show charles smile
c "А ты тусовался со всеми?"
show vincent smile3
v "Конечно."
show charles doubt
c "Должен признать, мне трудно представить, как ты пьёшь."
show vincent smile2
v "Почему же, у меня высокая устойчивость к алкоголю."
show vincent smile3
v "В отличие от многих."
show charles headache
c "Ааа, не напоминай."
c "Я проснулся от звуков того, как кого-то рвало в соседнем туалете."
show vincent smile4
v "А. Неприятно, не так ли?"

narrator2 "Всё написано у меня на лице."
narrator2 "И всё же образ Винсента, который опрокидывает алкоголь как стакан сока, кажется мне таким смешным,
что я не могу удержаться и смеюсь вслух."
narrator2 "Винсент бросает на меня вопросительный взгляд, так что я быстро пытаюсь сменить тему, пока он ничего не спросил."

show charles smile
c "Когда я пью, я просто хочу спать."
show charles smile2
c "Скучно, да?"
show vincent smile4
v "Хахаха. Вот как? А я думал, ты из тех, кто много болтает."
show charles doubt
c "Не... скорее наоборот, я замолкаю насовсем."
c "А потом засыпаю."
show charles sigh1
c "Думаю, я из тех, кому вызвали бы скорую, потому что спьяну решили бы, что я умер от смертельной дозы этанола."
v "Звучит так, будто ты говоришь по опыту."
show charles doubt
c "Ну..."

scene bg museum
with wiperight

narrator2 "Сама поездка ничем особенным не запоминается."
narrator2 "Художественные музеи мне никогда особо не нравились."
narrator2 "Во время одной из экскурсий Генриетта теряется, и я вызываюсь её найти."
narrator2 "К счастью, я замечаю её у статуи возле музея, с севшим телефоном."
narrator2 "Генриетта не отпускает мою рубашку, пока мы не возвращаемся к группе."

scene bg hostel
with wiperight

narrator2 "Ночь в отеле на обратном пути проходит не так гладко, как первая."
narrator2 "На этот раз мне приходится делить номер с парнем, которому всё равно, что другие видят, как он целуется со своей девушкой прямо в комнате."
narrator2 "А мне не всё равно, так что я хватаю куртку и сбегаю."

narrator2 "Комендантский час уже прошёл."

scene bg stairs
with dissolve

narrator2 "Наверное, не лучшая идея проводить ночь на лестнице отеля, но ладно."
narrator2 "Только я начинаю дремать, как кто-то трясёт меня за плечо."

show nightv at appearbottomleft
show nightc at appeartopright

v "—лер."
v "Эйлер."
v "Простудишься, если будешь спать здесь."
c "...?"

narrator2 "Это Винсент."
hide nightv
hide nightc

show charles neutral at right
c "А. Спасибо."
c "Я не хотел засыпать."
c "А ты почему не в номере в такой час?"
show vincent smile3 at left
v "Просто захотелось подышать свежим воздухом."
v "Я люблю ночные прогулки."
show charles contemplating
c "Нам же нельзя выходить из номеров ночью, знаешь?"
show vincent smile1
v "Тогда позволь спросить, почему ты здесь?"
show charles doubt
c "Э-э."
c "Наверное, я не любитель вуайеризма?"
show vincent question
v "?"
c "Нет, это прозвучало плохо. Забудь."
show vincent smile4
v "Хаха. Хорошо."
show vincent smile2
v "Полагаю, проблемы с соседом по номеру?"
show charles sigh1
c "Да, приятный способ это выразить."
show vincent smile3
v "Я мог бы выражаться менее красиво, но это оставило бы неприятный привкус."
hide vincent smile3
hide charles sigh1

narrator2 "Винсент смотрит на ночное небо."

show vincentlookup at appearbottomleft
v "Здесь хорошо."
v "Так тихо."
v "Мне не приходится просыпаться от криков."
show charleslookdown at appeartopright
c "..."

narrator2 "Я не знаю, что на это сказать, так что просто ковыряю кожу."
v "Прости, я наговорил лишнего."
c "Нет, это..."
narrator2 "Нормально? Жалко? Ужасно? ...Ничто из этого не подходит."
narrator2 "Я не тот, кому стоит это комментировать."
pause 0.5
narrator2 "Мы какое-то время сидим в тишине."
hide vincentlookup
hide charleslookdown
show vincent smile2 at left
v "Впрочем, ты собираешься возвращаться в номер?"
show charles smile at right
c "Не. Подожду ещё немного."
show vincent smile1
v "Понятно."
v "Что ж, тогда спокойной ночи."
c "Спокойной. Спасибо, что составил компанию."
show vincent smile3
v "С удовольствием."
hide vincent smile3
hide charles smile

narrator2 "Через полчаса я возвращаюсь в номер и обнаруживаю, что одноклассник крепко спит."
narrator2 "Вот урод."

narrator2 "Я засыпаю с мыслью, что было бы здорово ещё куда-нибудь съездить с классом."


# [High school] Education

scene 14
with dissolve
$ renpy.pause(3.0)
scene bg rooftop
with dissolve

call phone_start from _call_phone_start_2
call message_start("System notification", "1 входящее сообщение от: Винсент") from _call_message_start_2
call message_img("Vincent", "Не хочешь пообедать со мной?", "images/vincenticon.png") from _call_message_img_9
call message_img("Charles", "конечно, только возьму что-нибудь поесть", "images/charlesicon2.png") from _call_message_img_10
call message_img("Charles", "это на обычном месте?", "images/charlesicon2.png") from _call_message_img_11
call message_img("Vincent", "Да.", "images/vincenticon.png") from _call_message_img_12
call message_img("Vincent", "Тогда я пойду вперёд.", "images/vincenticon.png") from _call_message_img_13
call phone_end from _call_phone_end_2

narrator2 "Винсент любит есть на улице."
narrator2 "«Здесь тише», — говорит он."
narrator2 "После школьной поездки мы стали чаще проводить время вместе."
narrator2 "Иногда он зовёт меня пообедать — как сегодня."

show charles contemplating at right
with dissolve
c "Как думаешь, система образования несовершенна?"

show vincent question at left
with dissolve
narrator2 "Винсент подносит руку к подбородку, задумавшись."
v "Зависит от того, что ты называешь «несовершенством»."
show vincent smile2
v "Если главная цель образования — дисциплина, то иерархия необходима."
show charles neutral
c "Хмм..."
show charles contemplating
c "Я скорее думаю о том, чему нас учат."
show charles smile6
c "Возьмём, к примеру, сегодняшний тест."
show charles smile2
c "Ты на самом деле знаешь, что значит «энтропия изолированных систем никогда не убывает»? Можешь объяснить?"
show vincent smile4
v "Нет, не совсем. Я просто выучил материал, необходимый для ответов на вопросы."
show charles smile
c "Видишь?"
c "Ты выучил только тот ответ, который хотел увидеть учитель."
show charles suggesting
c "Мало того, что ты забудешь эти знания, так ты ещё и не поймёшь, о чём писал."
c "Мы заучиваем ключевые слова, смысла которых не знаем, и не получаем никаких практических знаний."
show vincent smile1 at left
v "Хорошо, я понимаю, к чему ты клонишь."
show charles smile6
show vincent smile2
v "«Если не можешь найти применения теоретическим знаниям, они бессмысленны», так?"
show vincent smile3
v "Однако я бы не стал использовать это утверждение как оправдание для безделья."
v "Или обвинять людей в плохих методах преподавания."
show charles sigh1 at right
c "Верно."
show charles smile
c "Я просто хотел, чтобы ты выслушал меня."
c "Если бы у меня была возможность, я бы сам что-нибудь изменил."
show charles sigh1
c "Было бы нелепо указывать другим, как им делать свою работу."
show vincent smile4
v "Я рад, что ты понимаешь."
show vincent question
v "Хотя я думаю, что ключевые слова используются не только в системе образования."
v "Пустые слова засоряют нашу речь в повседневной жизни."
show charles sigh2
c "Тогда СМИ целиком состоят из них."
show charles smile2
c "Это просто шаблонные фразы, которые гарантированно вызовут реакцию..."
show vincent smile2
v "...В то время как скрытая цель может быть совершенно иной."
show charles smile
c "Ага. Например, статьи, разносящие местные художественные выставки, на самом деле пишутся, чтобы их рекламировать."
show charles neutral
c "О, чёрт. Кажется, перемена скоро закончится."
c "А ты ещё не доел."
show vincent smile3
v "Хаха, не волнуйся за меня."
hide charles neutral
hide vincent smile3
narrator2 "Мы торопливо доедаем наш скромный обед и бежим на урок."


# [High school] Puberty

scene 15
with dissolve
$ renpy.pause(3.0)
scene bg corridor
with dissolve

narrator2 "Чем мы старше, тем более раздражёнными и несносными становятся все вокруг."
narrator2 "Они пытаются наладить связь, неуклюже, беспорядочно."
narrator2 "Что я в какой-то степени понимаю, но мне всегда было комфортно в собственной компании."
narrator2 "И в компании Винсента, но и он бывает утомителен."
narrator2 "Иногда он начинает разглагольствовать на темы, которых я не понимаю, и это становится нудным."
narrator2 "Мне, чёрт возьми, плевать на политику."
narrator2 "Вернись на свои форумы, ради бога."
narrator2 "Генриетта тоже не святая."
narrator2 "Я что, мазохист, раз мне нравится, когда она меня поливает грязью?"
narrator2 "По крайней мере, у неё такой же ужасный вкус в аниме."

show charles smile2 at center
c "Мисс Уорхол, вам просто необходимо проконсультироваться со мной по датинг-симам."
c "Мы могли бы заработать на этом состояние."
show anri sigh at left
h "Отвали, Эйлер."
h "Это не продастся."
show anri lookaway
h "Во всяком случае, здесь."
show anri angry
h "И не говори так громко!"
h "Другие девочки услышат!"
show charles sigh1
c "Сама виновата, что пытаешься казаться тем, кем не являешься~"
show charles smile2
c "Так как насчёт этого? Ты и я, додзин-кружок?"
show anri pissed
h "Нет. Я за всю жизнь не написала ни одной законченной истории."
show charles suggesting
c "Просто скопируй популярные тропы."
c "Все хотят только то, к чему привыкли."
show anri sigh
h "Просто уйди, Эйлер."
h "Ты надоедаешь. Иди донимай кого-нибудь другого."
hide anri sigh
hide charles suggesting
narrator2 "Разговор с мисс Уорхол всегда поднимает мне настроение."


# [High school] Heaven's Gate! Heaven's Gate!

scene bg noise
with pixellate

narrator2 "«Вы слышали про «Врата Рая»?»"
narrator2 "«Это организация, которая проповедует, что наш мир контролируют инопланетные кукловоды из другого мира»"
narrator2 "«Жесть, да?»"
narrator2 "«Значит ли это, что их мир реальнее нашего?»"
narrator2 "«Что вообще {i}реально{/i} в наши дни?»"
narrator2 "«Как думаете, нас могли бы спасти, если мы откажемся быть актёрами на этой сцене?»"
narrator2 "«Может, нам вообще стоит уйти!»"

scene bg rooftop
with pixellate

call phone_start from _call_phone_start_3
call message_start("System notification", "1 входящее сообщение от: Чарльз") from _call_message_start_3
call message_img("Charles", "что за всплеск веб-культов в последнее время?", "images/charlesicon2.png") from _call_message_img_14
call message_img("Vincent", "Ты про «Врата Рая»?", "images/vincenticon.png") from _call_message_img_15
call message_img("Vincent", "Вообще-то я помогал писать тексты для сайта.", "images/vincenticon.png") from _call_message_img_16
call message_img("Charles", "э— Что?! Правда?", "images/charlesicon2.png") from _call_message_img_17
call message_img("Vincent", "Конечно.", "images/vincenticon.png") from _call_message_img_18
call message_img("Vincent", "У любого контента есть авторы.", "images/vincenticon.png") from _call_message_img_19
call message_img("Vincent", "Это задумывалось как розыгрыш.", "images/vincenticon.png") from _call_message_img_20
call message_img("Vincent", "Ты же не думаешь на самом деле, что мы марионетки на ниточках?", "images/vincenticon.png") from _call_message_img_21
call message_img("Charles", "но текст, который ты написал, был ужасно убедительным", "images/charlesicon2.png") from _call_message_img_22
call message_img("Vincent", "Хахаха! Польщён.", "images/vincenticon.png") from _call_message_img_23
call message_img("Charles", "а почему именно врата рая?", "images/charlesicon2.png") from _call_message_img_24
call message_img("Vincent", "Мы хотели, чтобы это звучало масштабно, хоть это и розыгрыш.", "images/vincenticon.png") from _call_message_img_25
call message_img("Vincent", "Разве не звучит многообещающе?", "images/vincenticon.png") from _call_message_img_26
call message_img("Charles", "ага, претенциозно до чёртиков", "images/charlesicon2.png") from _call_message_img_27
call message_img("Vincent", "На самом деле это ничего не значит.", "images/vincenticon.png") from _call_message_img_28
call message_img("Vincent", "Так же, как не существует Царствия Небесного.", "images/vincenticon.png") from _call_message_img_29
call message_img("Charles", "то есть пустое обещание добродетели, да", "images/charlesicon2.png") from _call_message_img_30
call message_img("Charles", "но всё же, разве это не э-э. немного опасно?", "images/charlesicon2.png") from _call_message_img_31
call message_img("Charles", "люди могут поверить вам по-настоящему.", "images/charlesicon2.png") from _call_message_img_32
call message_img("Vincent", "Это было бы глупо, не находишь?", "images/vincenticon.png") from _call_message_img_33
call phone_end from _call_phone_end_3


# [Interlude] Rationality

scene 16
with dissolve
$ renpy.pause(3.0)
scene bg murderscene
with pixellate

show bennett neutral at center
e "Мистер Хонникер."
e "Как думаете, я бы вёл себя рациональнее, если бы убил свои оставшиеся эмоции?"
hide bennett neutral
show felix neutral at center
f "Не думаю, что мы можем быть рациональными без чувств."
f "Пациенты с повреждением префронтальной коры не способны испытывать эмоции."
show felix lookaway
f "Для них любое решение кажется таким же хорошим, как и другое."
f "Например, когда я думаю об убийстве кого-то, кто мне дорог, меня охватывает ужас."
f "Само собой, я бы никогда не сделал этого по прихоти."
show felix neutral
f "Таким образом, чувства необходимы для рационального мышления."
f "Мыло как побочный эффект подавляет функции префронтальной коры, верно?"
show felix lookaway
f "Я твержу это всё время, но принимать его тебе не на пользу."
f "Ты потеряешь способность отличать вес одного решения от другого."
hide felix lookaway
show bennett neutral2 at center
e "И что это значит?"
hide bennett neutral2
show felix neutral at center
f "Это значит, что убить меня и съесть печенье на завтрак будет для тебя морально равнозначно."
hide felix neutral
show bennett neutral at center
e "Хмм..."
hide bennett neutral
show felix lookaway at center
f "Я хочу сказать, что убивая свои эмоции, ты только ухудшишь своё общее психическое состояние."
show felix serious
f "Заботиться — это нормально, Беннет."
hide felix serious
narrator2 "Беннет хрипло смеётся."


# [High school] Charles' novel

scene 17
with pixellate
$ renpy.pause(3.0)
scene bg rooftop
with dissolve

narrator2 "Винсент заглядывает мне через плечо, пугая меня своим голосом."
show vincent smile2 at left
v "Ты что-то пишешь?"
show charles doubt at right
c "А... хаха... Это едва ли можно назвать писательством."

narrator2 "Феннелл перешагивает через скамейку и теперь сидит лицом ко мне."

show vincent question
v "Ты недоволен тем, что делаешь?"
show charles neutral
c "Нет, не совсем. Не больше, чем обычно. Просто..."
show charles worried
c "Я не знаю, как донести свои мысли до других."
show charles smile
c "Весь сюжет кажется слишком натянутым. Я бы бросил читать после первой страницы."
show vincent neutral
v "Хм."
v "Ты думаешь, что твои читатели глупы?"
show charles squint
c "Нет!"
c "Скорее, это моя вина, что я неуклюжий писатель, а не их."
show vincent smile1
v "Тогда ты им не доверяешь?"
show charles worried
c "...Не доверяю. То есть я очень хочу доверять."
c "Но я бы солгал, если бы сказал, что доверяю."
show vincent neutral
v "Понятно."
v "Если ты не можешь их переубедить, что бы ты ни делал..."
show vincent smile3
v "Почему бы не доказать, что тебе самому можно доверять?"
hide vincent smile3
hide charles worried

narrator2 "Винсент наклоняется ближе, вторгаясь в моё личное пространство, и я невольно отшатываюсь."

show speech1 at appearbottomleft
with dissolve
show speech2 at appeartopright
with dissolve

v "Покажи, что ты проделал исследование."
v "Что ты разбираешься в темах, с которыми работаешь."
v "Что ты вовлечён настолько же, насколько и твой читатель."
v "Что ты готов обнажить свой разум и душу."

narrator2 "Его присутствие внезапно становится подавляющим, Винсент нависает надо мной."
narrator2 "Моё дыхание сбивается."
narrator2 "Я чувствую себя маленьким."

c "Разве я не выставлю себя дураком, если признаю свои слабости?"
v "Да. Это сделает тебя уязвимым."
v "Это оставит тебя на виду."
v "Голым на людях."
v "С кишками наружу."
v "Подходите, щупайте."
v "Всего за $1.99."
v "Захватывающе, правда?"
c "Ты..."
v "И всё же именно ты будешь контролировать ситуацию."
v "Потому что раскрыть информацию было твоим осознанным решением, и именно ты обладаешь над ней властью."

hide speech1
hide speech2

narrator2 "С этими словами Винсент покидает мой личный пузырь и опускается на скамейку рядом со мной."

show vincent smile4 at left
v "Когда тебе нечего скрывать, ты получаешь и преимущество, и недостаток, но, на мой взгляд, оно того стоит."
show charles sigh2 at right
c "Хаа... Полагаю, это один из способов."
show charles smile2
c "На моём месте я бы предпочёл, чтобы произведение существовало отдельно от автора."
c "Если уж на то пошло, я бы предпочёл работать как можно более анонимно."
show vincent smile2
v "Да. Я не утверждаю, что мой подход подойдёт каждому."
v "Тебе стоит выбрать то, что подходит именно тебе."
show vincent smile1
show charles neutral
v "Но самое главное — не недооценивай своих читателей."
show vincent smile2
v "Заставь их почувствовать, что твоя история — лучшее, что они когда-либо переживали."
v "Заставь их почувствовать, что так они могут чувствовать только с тобой."
show vincent smile1
v "И вот пожалуйста! История, которой ты можешь гордиться."
show charles doubt
c "Хаха... в твоих устах это звучит как продажа своего разума другим."
show vincent smile3
v "Хаха! Правда?"
v "Я бы назвал это «делиться»."
show charles neutral
show vincent smile2
v "К тому же неискренность в работе приводит к безвкусным одноразовым текстам."
show vincent smile3
v "Хочешь ли ты писать такой одноразовый мусор?"

narrator2 "{i}Мистер Феннелл, вы интенсивны.{i}"

show charles drop
c "Это... очень много знаний для человека твоего возраста, мистер Феннелл."
show vincent smile4
v "Я просто говорю то, чему научился у более опытных писателей."
show vincent question
v "И, пожалуй, я действительно увлечён писательством."

narrator2 "{i}О. Я не знал.{/i}"
narrator2 "{i}Он тоже что-то пишет?{/i}"

show vincent smile2
v "Просто ты выглядел так, будто тебе нужен совет."
v "Достаточно ли были слова, которые я выбрал?"
show charles smile
c "Да. Спасибо. Я у тебя в долгу."
hide charles
hide vincent

show rooftoplunch at appearcenter
with dissolve

c "Кстати, хочешь прочесть то, что я написал на данный момент?"
c "Думаю, мне не помешала бы обратная связь."
v "Конечно."
v "Не жди пощады."
c "Давай, попробуй."
c "Тогда принесу тебе свою тетрадь на следующей неделе."
c "Там много написано, так что можешь не торопиться—"

narrator2 "Наш разговор обрывает школьный звонок."


scene bg black
with dissolve
$ renpy.pause(1.0)

scene bg classroom
with dissolve

narrator2 "В наш последний год старшей школы Винсент вступает в ученический совет
и приглашает меня сделать то же самое."

show vincent question at left
v "Разве ты не говорил, что хочешь повлиять на школьную жизнь, если получится?"
show vincent smile1
v "Думаю, это хорошая возможность."
show charles contemplating at right
c "Мне кажется, дело не в хороших идеях, а в умении убеждать других."
c "Чем ты и обладаешь."
show vincent smile2
v "И сейчас я использую это, чтобы убедить тебя попробовать."

narrator2 "{i}Ааргх, так настойчив.{/i}"

show charles sigh2
c "Ладно, хорошо. Я пойду с тобой."
show vincent smile3
v "Успех! Ты определённо пожалеешь."
hide vincent smile3
hide charles sigh2
pause 0.2
show joke at appearcenter3
with dissolve
c "А... Погоди! Это же противоположность слов поддержки!"
v "Хахаха!"

scene bg park
with dissolve

narrator2 "Уже за шесть вечера. Мы одни из последних учеников, покидающих школу."
narrator2 "Я потягиваюсь и позволяю себе протяжно зевнуть."

show charles sigh2 at left
c "Сегодняшнее собрание так утомило... Мне скоро нужен день без людей."
show vincent smile1 at right
v "Мм. Я могу это понять."
show charles sigh1
c "Говорит Винсент, который говорил всё собрание."
show charles squint
c "Откуда у тебя вообще силы на все эти споры?"
show vincent smile3
v "Хаха!"
v "Я просто наслаждаюсь хорошей дискуссией."
show charles squint
c "Скорее уж нецивилизованной перепалкой."
c "Все, по сути, пытались перекричать друг друга."
show vincent smile2
v "Захватывающе, правда?"
show charles sigh1
c "Не могу в это поверить."
show vincent smile1
v "Я шучу."
v "Это и правда было немного утомительно."
show vincent smile4
v "Я не большой любитель шума."
show vincent smile2
v "Однако мне пока не хочется идти домой."
show charles contemplating
c "Ну, погода неплохая."
c "Я как раз собирался пригласить тебя на прогулку."
show vincent smile1
v "Хорошо."
show vincent smile2
v "Пройдёмся немного молча?"
show charles smile5
c "Хороший план."
hide vincent smile2
hide charles smile5
narrator2 "Я позволяю взгляду расфокусироваться и чувствую, как мир вокруг замедляется."
narrator2 "Мы расходимся после часа прогулки по парку."
narrator2 "Чувствуя прилив сил, я весь вечер неторопливо изучаю предметы вперёд программы."

# [High school] Social media

scene 18
with dissolve
$ renpy.pause(3.0)
scene bg corridor
with dissolve

narrator2 "Мы ждём начала следующего урока."
narrator2 "Генриетта сидит рядом со мной на подоконнике и дремлет с учебником химии в руках."
pause 0.2
show socialmedia at appearcenter2
with dissolve
c "Я так устал от соцсетей."
c "Все так много говорят, но никто не говорит о том, что действительно важно."
c "И мне неприятно, что я тоже в этом участвую."
hide socialmedia
pause 0.2
show anristretch at appeartopright3
with dissolve
show nosepinch at appearbottomleft2
with dissolve
pause 0.5
narrator2 "Генриетта зевает и потягивается, затем щиплет меня за нос."

h "И о чём, по-твоему, тогда должны говорить люди, гений?"
h "И кто ты такой, чтобы решать, что важно, а что нет?"
c "Заткнись. Я знаю. Я просто говорю, что чувствую."
c "А я чувствую усталость."
hide anristretch
hide nosepinch
show anri sigh at left
h "Тогда твои суждения бесполезны."
h "Это как хотеть, чтобы подростковая мелодрама имела глубокий смысл."
show anri pissed
h "Хочешь чего-то глубокого — читай книгу."
h "Или иди поговори с Феннеллом."
h "Он как смесь психотерапевта и святого, так что неудивительно, что тебе это нравится."
show charles upset at right
c "Ну ты и принижаешь его!"
show charles smile6
c "Он как... бог."
show anri pissed
h "Человек."
h "Ты просто предвзят, потому что он тебя одобряет."
show charles contemplating
c "Ладно, справедливо."
show anri neutral
h "И всё же я не понимаю."
h "Что в нём такого хорошего?"
show anri pissed
h "Ты ведь поёшь ему дифирамбы просто потому, что он вежливый?"
show charles upset
c "Просто потому, что у него есть человеческая порядочность прилагать усилия, чтобы быть добрым к другим."
show charles smile2
c "Он трудолюбивый, надёжный, и после разговора с ним я всегда чувствую, будто поднялся на новый уровень человеческого сознания."
c "К тому же он ценит понятие личного пространства. В отличие от некоторых."
show anri sigh
h "Уф... ты уже закончил?"
show charles suggesting
c "Теперь ты просто ревнуешь."
show anri pissed
h "Иди нахрен, Эйлер."
show charles smile2
c "Видишь?"
c "Никакой человеческой порядочности."
show charles suggesting
c "Винсент бы сказал: «Не будешь ли ты так любезен отойти»."
show anri angry
h "Это одно и то же!"
show charles smile5
c "Хахаха. Можно и так сказать."
show charles contemplating
c "Интересно, злился ли он когда-нибудь на кого-нибудь."
show anri sigh
h "У него просто высокий самоконтроль."
show anri lookaway
h "А свой я потеряла где-то по дороге, когда пыталась доказать, что я не коврик, о который можно вытирать ноги."

narrator2 "{i}А. Так она всё-таки осознаёт своё поведение.{/i}"

show charles smile2
c "Злая Анри — лучшая Анри."
c "Вообще, любая Анри — это здорово."
show charles contemplating
c "Хотя я не могу сказать тебе не переживать об этом."
show charles smile5
c "Но ты мне нравишься такой, какая есть."
show anri lookaway
h "..."
show anri bashful
h "Ладно."

# [High school] Vincent comes to visit

scene 19
with dissolve
$ renpy.pause(3.0)
scene bg room
with dissolve

narrator2 "Винсент приходит ко мне делать исследовательский проект для школы."
narrator2 "Я встречаю его в своей комнате, всё ещё в резиновых перчатках."

show proud at appearcenter2
with dissolve
v "Эйлер."
v "Ты выглядишь довольным собой."
c "Ещё бы."
c "Уборка завершена!"
c "Одежда поглажена!"
c "Я могу спокойно сосредоточиться на учёбе."
hide proud
pause 0.3
show vincent smile4 at left
with dissolve
v "Хорошо."
show vincent smile2
v "Ты, похоже, особенно скрупулёзен, когда дело касается порядка."
show charles bashful at right
with dissolve
c "Я просто не могу сосредоточиться, когда что-то лежит не на своём месте."
c "В итоге я думаю об одном неотсортированном листке бумаги вместо того, чтобы заняться чем-то полезным."
show charles smile6
c "О, но это ещё не самое худшее."
show vincent smile4
v "Должно быть, нелегко."
show vincent question
v "Моё рабочее место в сравнении не очень организовано... хотя личных вещей у меня немного."
show charles neutral
c "Не любишь, когда вещи копятся?"
show vincent smile3
v "Это тоже. И, возможно, я не очень сентиментален."

narrator2 "Я на мгновение задумываюсь, правда ли это единственная причина, но решаю не давить."

show charles drop
c "({i}Сменим тему...{/i})"
show charles smile
c "Кстати, помнишь, как мы все помешались на коллекционировании наклеек и прочего?"
show vincent smile4
v "Да. Все были без ума от обменов."
show charles smile6
c "У меня до сих пор есть моя коллекция."
c "Я даже кошачьи игрушки не могу заставить себя выбросить."
show charles doubt
c "Немного стыдно."
show vincent question
v "Почему?"
show charles neutral
show vincent smile2
v "Ты, должно быть, очень их любил."
v "То, что у тебя есть любимые вещи, не делает тебя детским."
show charles doubt
c "Ну... да. Если так посмотреть..."
show charles smile6
c "А ты?"
c "Разве у тебя не было любимых вещей?"
show vincent smile1
v "А... нет."
v "Я покупал только популярные вещи, независимо от того, нравились они мне или нет."
show charles neutral
c "...О. Понятно. И что потом?"
show vincent smile3
v "Потом я выбрасывал их, как только они становились бесполезными."
hide vincent smile3
hide charles neutral

narrator2 "В этот момент взгляд Винсента казался... пустым."
narrator2 "Его лицо не выражало никаких особых эмоций, хотя он улыбался — что было ужасно неуместно."

narrator2 "На секунду показалось, будто мы говорим не о паленых наклейках с дигимонами, а о чём-то совершенно другом."

show charles drop at right
c "Ну, э-э. Да. Понятно."
c "У тебя, должно быть, нет интереса к материальным вещам. Это достойно восхищения."

narrator2 "Винсент немного медлит, затем отвечает."
show vincent smile1 at left
v "Да. Должно быть, дело в этом."
hide vincent smile1
narrator2 "Его слова звучат пусто."


scene bg black
with dissolve
$ renpy.pause(1.0)

scene 20
with dissolve
$ renpy.pause(3.0)
scene bg room
with dissolve

# [High school] Dating

show dawn at appearcenter2
with dissolve
pause 0.3
narrator2 "Скоро рассвет. Генри заснул на кресле-мешке с джойстиком в руках."
narrator2 "Анри приходит потусоваться по выходным."
narrator2 "Иногда она приводит своего брата, с которым нехотя нянчится."
narrator2 "Мы играем в видеоигры и едим снеки."
narrator2 "Когда Анри не в школьной обстановке, она гораздо менее напряжена."
narrator2 "Даже её голос звучит ниже, чем обычно."
hide dawn

show charles2 talk at right
c "Чёрт, твой брат хорош в ритм-играх."
show anri smiling at left
h "Ага, используй его как хочешь, если нужно набрать фулл-комбо."
show anri annoyed
h "Больше он всё равно ни на что не годен."
show charles2 drop
c "Не слишком ли ты строга?"
show anri reprimanding
h "Он этого заслуживает, ленивый болван."
show anri annoyed
h "Ты видел его оценки?"
h "Такое чувство, будто он поставил себе цель стать худшим учеником года."
show charles2 neutral
c "Может, его разум просто работает иначе, чем у остальных?"
show anri blank
h "Да, и это тоже."
show anri annoyed
h "Но по большей части он просто хочет играть в MMORPG целыми днями."
show anri grudge
h "Я хочу ему помочь, но я также хочу отдохнуть от всего этого дерьма."
h "Я устала работать на подработках, чтобы помогать родителям поддерживать его образ жизни."
show anri annoyed
h "Ты знаешь, сколько стоят консольные игры?"
h "Добавь к этому ежемесячную подписку на MMO, гача-крутки и мерч, и получишь мою месячную зарплату."
c "Твоим родителям не обязательно всё это покупать, знаешь ли."
show anri grudge
h "Генри говорит, что это его мотивирует, и если они не покупают, он просто отказывается выходить из комнаты."
show charles2 scratch
c "Ну и дела."
hide anri grudge
hide charles2 scratch

narrator2 "Анри смотрит в потолок, о чём-то размышляя."

show anri blank at left
h "Эйлер, я тут подумала."
show charles2 neutral at right
c "Да?"
h "А мы разве не встречаемся?"
show charles2 squint
c "Что?"
narrator2 "Анри начинает загибать пальцы."
h "Смотри, я остаюсь у тебя в пятый раз."
h "Ты водишь меня поесть в хорошие места и носишь мои сумки, когда я хожу по магазинам."
h "Ты даже присматриваешь за моим братом, когда я занята."
narrator2 "{i}Разве всё это не то, что сделал бы любой порядочный человек, мисс Уорхол...{/i}"
hide anri blank
hide charles2 squint

pause 0.4
show blunt at appearcenter2
with dissolve
c "Я не вижу, к чему ты клонишь."
c "Разве не ты вечно такая..."
c "«Аааа, хочу, чтобы кто-нибудь называл меня принцессой и водил на милые свидания~~»"
c "«Мы бы покупали парные вещи и обнимались на диване—»"
narrator2 "Анри пихает меня локтем. Сильно."
h "Да уж, до этого тебе далеко."
h "Пожалуйста, никогда больше не пародируй меня этим писклявым голосом."
hide blunt

show anri blank at left
h "И всё же, как нам это назвать?"
show charles2 talk at right
c "Нужен какой-то конкретный термин?"
c "Если ты о том, чтобы стать собственностью друг друга, то я против."
show charles2 squint
c "Никто никому никогда не принадлежит."
c "И всё же почему-то все считают, что бессмысленный набор букв может привязать людей к ним."
h "Разве это не нормально? Хотеть чего-то, что можно назвать своим?"
show charles2 scratch
c "Меня это коробит."
c "Это означало бы относиться к другим как к товару."
show charles2 talk
c "Что, в свою очередь, способствует образу мышления, присущему капиталистическому обществу."
show anri annoyed
h "Аргх, ты просто обязан был приплести сюда свою бессмысленную философию."
show anri reprimanding
h "Скажи это нормальными человеческими словами."
show charles2 smile
c "Извини."
c "Я просто пока не знаю."
narrator2 "Анри вздыхает."
show anri smiling
show charles2 neutral
h "Ну, я тоже."
show anri blank
h "Погоди, дай-ка я кое-что попробую."
hide anri blank
hide charles2 neutral

narrator2 "Анри наклоняется и целует меня."

show anri blank at left
h "Ну? Как тебе?"
show charles2 neutral at right
c "Хм..."
show charles2 thinking
c "Это должно было быть чем-то потрясающим, к чему ведут все истории..."
c "Но я не почувствовал ничего особенного."
show anri blank
h "А если бы это было... хмм... с кем-то другим?"
show charles2 neutral
c "Эм, думаю, было бы то же самое."
show charles2 thinking
c "Ты же знаешь, мне не очень комфортно с физическим."
show charles2 laugh
c "Со мной всё-таки что-то не так?"
show anri reprimanding
h "Хочешь, чтобы я тебя ударила?"
show anri annoyed
h "Разве не ты вечно произносишь тирады о том, что все переживают жизнь по-разному?"
show anri blank
h "То, что я не понимаю, не значит, что это твоя вина."
show charles2 lookaway
c "..."
show charles2 scratch
c "Прости. Просто мне кажется, что я постоянно подвожу людей."
show anri annoyed
show charles2 neutral
h "Тогда найди такого же нытика, как ты, ей-богу."
show anri smiling
h "Или перестань переживать из-за этого."
h "Посмотри на Феннелла, он вполне комфортно чувствует себя в собственной компании."
show charles2 talk
c "Но Винсент всегда окружён людьми."
show charles2 neutral
c "Он начал замыкаться в себе только недавно."
show anri blank
h "Я разговаривала с ним всего несколько раз."
h "Казалось, его там даже нет."
h "Он не слушает, что ты говоришь."
show anri smiling
h "Так что мой вывод: он полон дерьма."
h "Но, по крайней мере, он доволен этим."
show charles2 smile
c "Может, ему просто было скучно рядом с тобой?"
show anri blank
h "Может. Но он такой буквально со всеми."
h "А ты довольно плохо разбираешься в людях."
h "Спорю, Феннелл из тех, кто заселил бы планету своими клонами и был бы этим доволен."
show charles2 laugh
c "Хахаха! Это ещё откуда?"
show charles2 smile
c "Если бы я клонировал себя или разделил свою личность на части, всё закончилось бы массовым самоубийством."
show anri annoyed
h "Теперь ты какой-то странный."
show anri smiling
h "В общем."
h "Наверное, глупо пытаться вылепить из тебя то, чем ты не являешься."
h "Даже если делать всё, что делает романтический партнёр,
это бессмысленно, если ты этого не чувствуешь."
show charles2 neutral
c "..."
c "Прости."
h "Опять ты за своё."
h "Тут должно быть «спасибо», не так ли?"
show charles2 smile
c "Ты права."
show charles2 laugh
c "Спасибо, Анри."


# [High school] Paralysis

scene 21
with dissolve
$ renpy.pause(3.0)
scene bg room
with dissolve

narrator2 "Я просыпаюсь с головной болью и бреду в ванную чистить зубы."
narrator2 "Я смотрю в зеркало и замечаю, что моргаю только одним глазом."
narrator2 "Странно."
narrator2 "Но ладно."
narrator2 "Школа идёт как обычно, пока на пятом уроке я не начинаю чувствовать сильную усталость."
narrator2 "{i}Что-то не так.{/i}"
narrator2 "В итоге я звоню маме."
narrator2 "Она всегда знает, что делать."

scene bg hospital
with dissolve

y "Похоже, у вашего сына паралич Белла. Восстановление может занять около месяца."

narrator2 "Отлично. Из всех редких болезней моё тело решило подхватить именно эту."
narrator2 "Пропустить месяц школы перед экзаменами звучит как худший сценарий."
narrator2 "Всего лишь половина лица остаётся неподвижной, но всё тело кажется онемевшим."
narrator2 "Я едва могу сфокусироваться на экране телефона, набирая ответ Анри, которая настолько заинтересовалась, что решила выяснить причину моего внезапного исчезновения с урока."

call phone_start from _call_phone_start_4
call message_start("System notification", "1 входящее сообщение от: Анри") from _call_message_start_4
call message_img("Anri", "ты как?", "images/anriicon2.png") from _call_message_img_34
call message_img("Charles", "лёг в больницу с параличом лица", "images/charlesicon2.png") from _call_message_img_35
call message_img("Anri", "это что за хрень", "images/anriicon2.png") from _call_message_img_36
call phone_end from _call_phone_end_4

narrator2 "«Что за хрень» — действительно."
narrator2 "Один глаз не моргает, а рот застыл в перекошенной гримасе."
narrator2 "Слава богу, никто не придёт навестить."
narrator2 "Я закрываю глаза (один — вручную) и надеюсь, что онемение пройдёт к утру."
narrator2 "Не проходит."
pause 0.5
narrator2 "Больничная еда безвкусна."
narrator2 "Это, впрочем, неважно, ведь сегодня меня выписывают."
narrator2 "В больницах дольше двух дней не лежат, если только у тебя нет смертельной травмы."
narrator2 "Мать попросила знакомых подвезти меня домой."
narrator2 "Затем последовали две недели таблеток и сна по 24 часа, и ещё две недели разглядывания потолка, потому что мой разум не мог сосредоточиться ни на чём другом."

scene bg room
with dissolve

m "Генриетта заходила, пока ты спал. Она принесла распечатки из школы."
c "Благослови её Бог."

narrator2 "Среди вещей, которые принесла Анри, я нахожу тетрадь с именем Винсента."
narrator2 "«Надеюсь, эти конспекты окажутся полезными. Скорее поправляйся», — гласила записка внутри."
narrator2 "Мне стыдно."
narrator2 "Я стал обузой для них обоих."
narrator2 "Я пытаюсь отогнать это чувство и быть искренне благодарным, но меня душит вина."
narrator2 "Я должен нагнать."
narrator2 "Стать лучше."
narrator2 "Способнее."
narrator2 "Если я не опережаю других, то моя самооценка не больше нуля."
narrator2 "Я—"
narrator2 "Мне нужно поскорее отблагодарить людей, которые обо мне заботятся."

scene bg black
with dissolve
narrator2 "Когда я наконец смог выйти на улицу после того, что казалось вечностью, одуванчики были в полном цвету."


# [High school] Care

scene 22
with dissolve
$ renpy.pause(3.0)
scene bg corridor2
with dissolve

narrator2 "В последнее время Винсент не отрывается от тетради."
narrator2 "Он определённо что-то пишет, но я никогда не лезу с расспросами."

show vincent question alter at left
with dissolve
v "Мне кажется, есть два пути к написанию."
v "Быть тем, у кого власть, или дать власть своим читателям."
show vincent smile2 alter
v "Можно написать произведение настолько безупречное и завершённое, что поражённый читатель лишится дара речи..."
show vincent smile1 alter
v "Или создать несовершенную, кажущуюся незаконченной работу, побуждая читателя внести свой вклад лучшими идеями."
show vincent smile2 alter
v "Что бы ты предпочёл?"
show charles doubt at right
with dissolve
c "Хмм... Играть в бога или выставлять себя дураком... действительно трудный выбор..."
show vincent smile1 alter
v "Так что?"
show charles smile
c "Второе звучит как меньшее давление, так что выберу его."
c "Так каждый читатель может стать соавтором, даже если посмеётся надо мной."
show vincent smile2 alter
v "Понятно."
show charles smile6
c "К тому же, если что-то считается идеальным, его можно только копировать, не создавая ничего нового."
c "Это не кажется мне особо творческим."
show charles smile6
c "А что важнее, какой бы был твой выбор?"
show vincent smile3 alter
v "Мой? Ну, как думаешь?"

narrator2 "{i}Думаю, ты хочешь оставить это риторическим вопросом.{/i}"

show charles neutral
c "Кстати, как твои оценки?"
show vincent smile2 alter
v "Ну, похоже, я буду одним из немногих приглашённых на церемонию награждения."
show charles neutral
c "Вау. Ты потрясающий."
show vincent smile4 alter
v "Хаха. У меня не было особого выбора."
show vincent question alter
v "Думаешь, ты сможешь окончить школу с отличием?"
show charles bashful
c "Не. Я полностью завалил химию и математику."
show charles doubt
c "Мне потребовалось время, чтобы смириться с тем, что я не такой уж умный."
show charles smile2
c "Жаль, что я вырос с мыслью, что успехи в учёбе гарантируют мне надёжное будущее."
c "Или хоть что-нибудь."
show charles doubt
c "Сейчас мне просто хочется проспать всю жизнь."
show vincent smile4 alter
v "Хахаха."
show vincent neutral alter
v "Кстати."
v "Как себя чувствует твоя мама?"
show charles neutral
c "Она... нормально. Как ни удивительно."
show charles smile6
c "Я тоже изо всех сил стараюсь ей помогать."
c "Даже если это значит работать в рознице."
show vincent smile2 alter
v "Не сомневаюсь."
show charles contemplating
c "Раньше она была гораздо агрессивнее."
c "Но на меня руку никогда не поднимала."
c "Всегда что-то другое."
c "Посуда, одежда, книги."
show charles worried
c "Единственное, о чём я жалею, — что в детстве я пытался сделать её менее агрессивной, говоря, что убью себя."
c "Это было крайне эгоистично с моей стороны."
show vincent smile1 alter
v "Ты был ребёнком."
show vincent smile4 alter
v "Ты не знал ничего лучше."
show charles contemplating
c "И всё же это так странно."
c "Из всех решений мой четырёхлетний разум всегда прыгал к самоубийству."
hide charles contemplating
hide vincent smile4 alter

narrator2 "Винсент касается синяка на щеке не вполне осознанно."

show charles bashful at right
c "Наверное, я просто хотел шантажом вызвать у неё заботу."
show vincent neutral alter at left
v "...Понятно. Значит, и тебе эта идея не чужда."
show charles neutral
c "Что ты имеешь в виду?"
show vincent smile3 alter
v "Ничего."
v "Не волнуйся."
show charles squint
c "Звучит подозрительно."
show charles smile5
c "Но раз ты не хочешь говорить об этом, я отстану."
show vincent smile1 alter
v "Спасибо."
hide charles smile5
show vincent smile3 alter at center
v "Мне было бы неприятно, если бы меня жалели."

scene bg black
with dissolve
$ renpy.pause(1.0)

# [Anri gets stabbed with a knife]

scene 23
with dissolve
$ renpy.pause(3.0)
scene bg outsidehouse
with dissolve

show anri neutral at center
h "Хмммм..."
h "Может, не стоило приходить без предупреждения."
h "Но это же Чарльз, так что он не будет сильно против."
h "Всё равно я просто верну книгу и пойду домой."
narrator2 "{b}Щёлк!{/b}"
show anri worried
h "Открыто..."
show anri sigh
h "Хаа..."
h "Боже, когда они уже починят замок?"
h "Уже месяц, как он такой."

scene bg stairway
with dissolve
show anri neutral at center
h "Это место и так ад. Неужели им так трудно приложить хоть немного усилий, чтобы сделать его чуть безопаснее?"
h "..."
show anri worried
h "(Лифт едет слишком долго...)"
h "(Кто-то только что зашёл?)"
hide anri worried
with vpunch
show assault1 at appearbottomleft2
h "...!"
u "Молчи, и никто не пострадает."
show assault2 at appeartopright2
h "МММННФФФ!"
with vpunch
u "Сука! Прекрати орать!"
h "...!"
with vpunch
h "Помогите, кто-нибудь!"
narrator2 "Я слышу, как кто-то открывает дверь этажами выше, и лай собаки."
with vpunch
u "Аргх..."
with hpunch
hide assault1
hide assault2
pause 1
show assault3 at appearcenter
h "..."
h "Он... убежал...?"
h "Я не могу здесь оставаться..."

scene bg elevator
with fade

narrator2 "..."

scene bg insideelevator
with fade

show huh at appearatright
pause 1
h "Кровь..."
narrator2 "..."

scene bg door
with fade

narrator2 "{b}ДЗЗЗЗЗЗЗЫНЬ{/b}"
narrator2 "{b}ДЗЗЗЗЗЗЗЫНЬ{/b}"
narrator2 "{b}ДЗЗЗЗЗЗЗЫНЬ{b}"
narrator2 "{b}ДЗЗЗЗЗЗЗЗЗЫНЬ{b}"

scene bg entryway
with dissolve

c "Кто бы это мог быть?"
c "Может, притвориться, что нас нет дома..."

show shock2 at right
show shock1 at appearbottom2

c "...!"
c "Анри?!"
narrator2 "За ней тянется кровавый след."
narrator2 "Кровь продолжает капать, пачкая пол."
hide shock2
hide shock1

show help at center
c "Что случилось?"
c "Чёрт, ладно, не говори."
c "Мам, вызови скорую."
c "Анри, я помогу тебе лечь, хорошо?"
h "Кровь... будет везде..."
c "Не переживай об этом."
c "Всё будет хорошо."
hide help
narrator2 "Если только лёгкое не пробито."
show wound1 at appearbottom2
c "Вот."
c "Прости за самодельную подушку из шарфа. Скоро принесу тебе настоящую."
h "..."
c "Попробую остановить кровотечение."
c "Но, э-э, у меня только теоретические знания об этом. Прости, если будет больно."
c "Мама погуглит, как правильно это делать, так что доверься нам."
narrator2 "Анри молчит."
narrator2 "Должно быть, она в шоке."
narrator2 "Я помогаю ей снять рубашку и смотрю на рану, стараясь не фокусироваться на сочащейся крови."
narrator2 "Это определённо ножевое ранение."
show wound2 at appeartop2
pause 1
c "Так, этого должно хватить."
narrator2 "Я бросаю окровавленную рубашку в холодную воду и вздыхаю."

scene bg black
with dissolve

narrator2 "Скорая приезжает быстро."
narrator2 "Я еду за ней в больницу, надеясь, что ничего серьёзного."

scene bg hospital
with dissolve

show hospitaltalk1 at appearbottomleft2
show hospitaltalk2 at appeartopright2

narrator2 "Когда я снова вижу Анри, на её лице то же отсутствующее выражение."
c "Что сказали врачи?"
h "Внутренние органы не задеты."
h "Но останется шрам."
c "Это хорошо."
h "Это паршиво."
h "Почему такое случается?"
h "Разве все не могут жить в мире?"
hide hospitaltalk2
narrator2 "Она начинает плакать."

show hospitaltalk3 at appeartopright2
h "Почему я должна остерегаться каждого человека на улице?"
h "Почему я должна бояться ходить одна?"
c "..."
c "Я тоже боюсь."
c "С тех пор как мы переехали в то место, я параноидально реагирую на каждый звук."
c "Тараканов мы вывели, но соседи остались."
c "Хочешь, достану тебе перцовый баллончик? У меня в сумке есть."
h "Ненавижу это."
h "Сам факт, что ты говоришь о таких вещах, как о чём-то обыденном."
c "Но они и есть обыденность."
c "Мою маму больше года преследовал какой-то псих."
c "Меня недавно ударили разбитой бутылкой на улице."
c "Собаку нашего соседа загрызла стая бродячих."
c "Жизнь полна таких несчастий."
h "К чёрту это."
h "Это несправедливо."
c "Несправедливо."
c "Но мы ничего не можем с этим поделать, не так ли?"
h "Ты всегда такой."
h "Игнорируешь проблему вместо того, чтобы что-то с ней делать."
c "..."
c "Мисс Уорхол."
h "Что? И что за внезапная формальность?"
c "Я не успел спросить, что именно там произошло?"
h "...Я сама не понимаю. Всё произошло так быстро."
h "Он велел мне молчать, но я всё равно кричала во всё горло."
h "Может, ему просто нужна была моя сумка."
h "Может, что-то другое."
h "Я не знаю."
h "Я просто хотела вернуть книгу."
hide hospitaltalk3
hide hospitaltalk1
narrator2 "Анри отворачивается и плачет в подушку."


# [Interlude] Wounds

scene 24
with dissolve
$ renpy.pause(3.0)
scene bg felixlab
with pixellate

show examination at appearcenter2

f "Так, осмотр окончен."
f "Я продезинфицирую оборудование."
f "Можешь одеваться."
e "Спасибо, мистер Хонникер."
hide examination

show bennett neutral2 at left
e "Ну, как оно?"
show felix neutral at right
f "Хмм... не думаю, что эти синяки когда-нибудь заживут."
f "Разве что содрать с тебя кожу и полностью заменить ткань."
show bennett neutral
e "..."
show felix lookaway
f "Да. Не думаю, что ты этого хочешь."
f "Даже если ты эмоционально мёртв без медикаментов, будет адски больно."
show felix serious
f "Тут не посмеёшься."
show bennett mocking
e "Если это про улыбку, я всегда могу вам её подарить. Видите?"
e "Прямо как меня учили в Лабораториях."
show felix lookaway
f "Прекрати. Это не смешно."
show bennett neutral2
e "Странно, мистер Хонникер."
e "Я так очерствел к жестокости и насилию, что больше не чувствую ни грусти, ни шока."
e "Не думаю, что я способен и плакать."
e "Или вообще что-либо чувствовать."
show bennett neutral
e "Всё просто... обыденно."
show felix neutral
f "Ну, люди — адаптивный вид."
f "Если ты каждый день видишь одни зверства, не можешь не привыкнуть к ним."
show bennett turnaway
e "Да, наверное, вы правы."
e "Забудьте, что я что-то сказал."
show felix serious
f "Ты так сильно ненавидишь трезвость?"
show bennett neutral2
e "Когда я трезв, у меня появляются мысли."
show bennett mocking
e "Я бы предпочёл не думать, мистер Хонникер."
e "Это должно быть вашим делом."
show bennett turnaway
e "Спокойной ночи."
hide bennett turnaway
show felix lookaway
f "..."
show felix neutral
f "Ну, он прав."
f "Мне действительно не стоит этим заниматься."
show felix lookaway
f "Мне нужно сосредоточиться на исследованиях, пока есть время."

scene bg black
with pixellate
$ renpy.pause(1.0)

# [High school] Novel

scene 25
with dissolve
$ renpy.pause(3.0)
scene bg park rainy
with dissolve

narrator2 "Мы снова гуляем по парку после школы."
narrator2 "Погода не особо хорошая, но у меня есть зонт."
narrator2 "Винсент не против дождя, а я против, так что я следую за ним, как дворецкий богатого дома."
narrator2 "Его горло перебинтовано."
narrator2 "Винсент не заводит об этом речь, а я не спрашиваю."

narrator2 "Мы останавливаемся на небольшом мосту."

show rain at appearcenter

v "О, есть кое-что, о чём я давно хотел тебе рассказать."
c "Не может быть! Это признание в любви, мистер Феннелл?"
v "Почти."
v "Я пишу роман."
c "О. А как он называется?"
v "Эфирный альманах."
c "Звучит изысканно."
v "Я всё ещё в процессе написания, и, честно говоря, предстоит много работы,
но несколько глав я уже опубликовал."
v "Если захочешь прочесть, я с радостью поделюсь."
c "Конечно. Ты же не можешь писать плохо."
v "Хаха. Спасибо за доверие."
v "Это сборник коротких рассказов, сосредоточенных вокруг одного божественного существа."
v "Ему нужно много доработок, и я не ожидаю, что моя целевая аудитория старше меня."
v "Тем не менее это работа, которую я очень люблю."

hide rain

narrator2 "Впервые я слышу, чтобы он употреблял слово «люблю» по отношению к чему-либо."

scene bg black
with dissolve

narrator2 "«Мне стоит прочитать это поскорее», — подумал я, но в итоге откладывал до самого последнего момента."
narrator2 "Письмо — зеркало души."
narrator2 "Я боялся, что мой воображаемый образ Винсента разобьётся, когда я загляну в него."

# [Interlude] Aether Almanac

scene 26
with dissolve
$ renpy.pause(3.0)
scene aa1
with pixellate

narrator2 "В Земле Вечности жила Учёная."
narrator2 "Изгнанная с родины за ересь против их верований, она решила путешествовать по миру, чтобы увидеть все его чудеса."
scene aa2
with dissolve
narrator2 "Она видела, как цивилизации возвышаются и рушатся, как взрываются звёзды и возникают новые формы жизни."
narrator2 "После тысяч лет странствий её конечности начали слабеть."
scene aa3
with dissolve
narrator2 "Она шла и шла, пока не споткнулась и не упала на землю."
narrator2 "Так она лежала несколько дней, не в силах подняться самостоятельно."
narrator2 "Люди проходили мимо."
narrator2 "Кто-то спрашивал, не плохо ли ей."
narrator2 "Кто-то жалел её и давал еды."
narrator2 "Кто-то давал советы, как встать на ноги."
narrator2 "Но никто не протянул руку."
narrator2 "Однажды она почувствовала, как кто-то поднимает её ослабевшее тело."
scene aa4
with dissolve
narrator2 "Она подняла взгляд и увидела существо, которое не могла толком описать, ведь его облик постоянно менялся."
narrator2 "Это было самое завораживающее зрелище, которое она когда-либо видела."
narrator2 "«Кто ты?» — спросила Учёная."
narrator2 "«Меня нельзя определить простыми словами», — рассмеялось оно, позабавленное её вопросом."
narrator2 "«Некоторые зовут меня Белой Королевой, но это лишь одна из многих моих масок.»"
narrator2 "«Я не мужчина и не женщина. Ибо я не человек.»"
narrator2 "«Говорят, встреча со мной — великое благословение, случающееся раз в много миллионов лет.»"
narrator2 "«А потому как насчёт того, чтобы я исполнил одно твоё желание? — предложило существо. — Скажи, чего ты желаешь?»"
narrator2 "Учёная подумала о безграничных знаниях, сокровищах мира и безупречном здоровье, но ни одно из этих чудес её больше не интересовало."
narrator2 "«Можешь ли ты остаться рядом со мной?» — спросила она, и голос её слабел, пока до неё доходило, что она устала от одиночества."
narrator2 "«К сожалению, я не могу исполнить это желание, ибо ничто не может связать меня», — был ответ божественного существа, и Учёная опустила голову."
narrator2 "«Однако если тебе нужен спутник на всю жизнь...»"
narrator2 "Без всякого предупреждения существо оторвало палец Учёной, и из него выросла её точная копия."
narrator2 "Пока Учёная кричала от пронзившей её острой боли, безжалостный бог заговорил снова."
scene aa6
with dissolve
narrator2 "«Оно знает всё, что делаешь ты, и понимает тебя лучше, чем кто-либо когда-либо сможет.»"
narrator2 "«Оно никогда не покинет тебя и останется с тобой в жизни и в смерти.»"
narrator2 "«Когда твоё зрение угаснет, оно станет твоими глазами.»"
narrator2 "«Когда ты потеряешь силу в ногах, оно понесёт тебя в своих объятиях.»"
narrator2 "«Вместе вы — одно.»"

scene bg black
with dissolve
narrator2 "Мне снится, что я падаю в яму, полную одинаковых трупов, и просыпаюсь в холодном поту."


# [High school] Popularity

scene 27
with pixellate
$ renpy.pause(3.0)
scene bg room
with dissolve

narrator2 "Анри лениво листает телефон, пока я бьюсь над прохождением миссии в шутере, в который играю."

show anri2 neutral at right
h "Ого, Феннелл и правда популярен."
h "Я только что поискала его роман, и у него штук пятнадцать фан-сообществ."
show charles2 neutral at left
c "О."
show anri2 squint
h "Чего ты так удивляешься?"
h "Разве ты не его фанат или что-то в этом роде?"
show charles2 scratch
c "Прекрати, я не слепой последователь."
show charles2 neutral
c "Я на днях читал его произведение."
c "Это хорошо. Правда хорошо."
c "Но..."
show charles2 squint
c "Мне не понравилось."
show anri2 surprised
h "Ого, ладно."
h "Объяснишь?"
show charles2 lookaway
c "Ну... главная тема его историй в том, что спасти себя можешь только ты сам."
c "Как будто других людей не существует или они не могут помочь, даже если рядом."
c "Его персонажи либо выбирают одиночество, либо оказываются в обстоятельствах, где их окружают они сами."
show charles2 thinking
c "Тебе не кажется, что так думать — ограниченно?"
show anri2 squint
h "Ого, Эйлер..."
h "Я знала, что ты тупой как пробка, но не до такой же степени."
show charles2 squint
c "В смысле?"

narrator2 "Анри потирает виски и бросает на меня укоризненный взгляд."

h "Слушай."
h "Тебе всё это никого не напоминает?"


scene bg black
with dissolve
$ renpy.pause(1.0)

# News

scene bg noise2
with pixellate

narrator2 "{b}СРОЧНО{/b}: на берегу найдены мёртвыми молодые люди в возрасте 12–16 лет..."
narrator2 "...Мотивы их смерти остаются неясными..."
narrator2 "...Многочисленные источники сообщают, что все они были частыми посетителями сайта сообщества «Врата Рая»...
веб-культа, верования которого, возможно, привели их к самоубийству—"

scene bg black
with dissolve
$ renpy.pause(1.0)
scene bg classroom
with dissolve

narrator2 "Винсент пропускает школу три недели."
narrator2 "Когда я снова вижу его, на его лице приклеена маска."
pause 1
show vincentfennell at appearcenter2
narrator2 "Винсент Феннелл..."
show vincentfennell2 at appearcenter2
narrator2 "{i}Улыбается.{/i}"

scene 28
with dissolve
$ renpy.pause(3.0)
scene bg morgue
with pixellate

# Felix's death scene

narrator2 "В морге темно."
narrator2 "Мы сидим на холодном керамическом полу."
narrator2 "Феликсу Хонникеру осталось жить недолго."

show bennett neutral at left
e "Как вы себя чувствуете, мистер Хонникер?"
show felix lookaway at right
f "Устал. Но это не новость."
show felix serious
f "Все не спят всю ночь из-за меня?"
show bennett neutral2
e "Да. Даже Флоренс не поскупилась на мыло."
narrator2 "Феликс вздыхает."
show felix lookaway
f "Хотя я ничем не заслужил такого отношения, вы все решили вести себя глупо."
show bennett turnaway
e "..."
show felix smile
f "Чего ты дуешься, дурачок?"
f "Завтра ты меня увидишь."
show bennett turnaway
e "..."
e "Это будете не вы."
show felix lookaway
f "Сомневаюсь, что кто-нибудь заметит разницу."
f "Я ведь не сделал ничего примечательного за свою жизнь."
show bennett neutral2
e "Вам было до меня дело."
show bennett turnaway
e "Хотя... вам было дело до всех."
e "Прямо как Генри."
e "...До того, как он заболел."
show felix lookaway
f "..."
f "Это несправедливо."
f "Мы оба знаем, что я копия."
show bennett mocking
e "Сначала мистер Хонникер говорит мне, что заботиться — это нормально, а потом жалуется, когда я забочусь. Так что же?"
show felix lookaway
f "..."
show felix serious
f "Ты веришь в Бога, Беннет?"
show bennett neutral
e "Нет."
show bennett neutral
e "Генри Хаксли не настолько мелок."
show felix lookaway
f "...Понятно."
show felix smile
f "Тогда, должно быть, то же самое относится и ко мне."
show bennett turnaway
e "..."
hide bennett turnaway
hide felix smile

pause 0.5

show bennett final at appeartopright2
e "Мистер Хонникер."
e "В следующий раз я не стану с вами дружить."
show felix final at appearbottomleft2
with dissolve
f "Тогда это обещание."

scene 29
with pixellate
$ renpy.pause(3.0)
scene bg corridor2
with dissolve

# [College] Exams

narrator2 "Экзамены — это стресс, но я к ним вполне готов."
narrator2 "В конце концов, я всегда был прилежным учеником."
narrator2 "На языковом экзамене меня ставят в пару с Анри, и мы сдаём его блестяще."

narrator2 "Винсент же остаётся таким же далёким, как всегда."

narrator2 "За последний месяц мы совсем не разговаривали."
narrator2 "Интересно, о чём он думает."

show vincent construct2 at center
with pixellate

narrator2 "«Как досадно. Я не могу найти тем для разговора с тобой, Эйлер.»"

narrator2 "{i}Нет, нет. Винсент не настолько мелочен.{/i}"

show vincent construct

narrator2 "«Сам факт, что ты подумал обо мне так, делает мелочным тебя.»"

narrator2 "{i}Правда на твоей стороне, воображаемый мистер Феннелл.{/i}"

hide vincent construct

narrator2 "«Я понял, что то, как я использую слова, влияет на окружающих,
поэтому решил дистанцироваться от людей, которые легко поддаются влиянию.»"

narrator2 "{i}...Правдоподобнее.{/i}"
narrator2 "Но разве это не означает, что он очень невысокого обо мне мнения?"
narrator2 "Аргх."
narrator2 "Нет гарантии, что мы будем поддерживать связь и после выпуска."
narrator2 "Я не могу избавиться от нарастающего чувства досады и в итоге теряю сон по ночам."

narrator2 "Я так тревожусь, что решаю обсудить это с Анри."
narrator2 "Она любит поесть, так что я заманиваю её приглашением в кафе."

scene bg cafe
with dissolve

show anri angry at left
h "Он написал ЧТО?!"
hide anri angry
narrator2 "Анри вонзает вилку в черри на своей тарелке."
narrator2 "Он лопается с хлопком."
show charles drop at right
c "(А... Может, не стоило ей говорить...)"
show charles denial
c "Ну и что, что он лидер культа!"
show charles worried
c "Я хочу снова поговорить с ним."
show charles upset
c "К тому же он только помогал писать тексты."
c "Он же не участвовал в их деятельности."
show anri disbelief at left
h "Э-э... Твой моральный компас только что развернулся на 180 градусов..."
show charles denial
c "Слушай, я уверен, что он понимает вес своих поступков."
show charles upset
c "Его нынешняя изоляция — просто сдерживание ущерба."
show anri disbelief2
h "Ты уверен, что он не просто контролёр, которому нравится иметь власть над другими?"
show charles denial
c "Боже, Анри. Мы вообще об одном и том же человеке говорим?"
show charles worried
c "Он самый тактичный из всех, кого я знаю. Он бы не..."
show anri pissed
h "Если ты покончишь с собой, потому что он скажет тебе, что твой воображаемый мир станет реальным, не приходи ко мне плакаться."
show charles suggesting
c "Нельзя плакаться, если ты мёртв, мисс Уорхол."
show anri sigh
h "Аргх."
show charles neutral
h "В общем."
show anri lookaway
h "Феннелл опасен, понятно?"
h "Такие люди причиняют вред другим, даже не осознавая этого."
h "Этот случай это подтвердил."
show anri angry
h "Если он писатель, он должен нести полную ответственность за послания, которые передаёт."
h "И не говори мне «они сами виноваты»."
show charles headache
c "Но это так! У каждого своя голова на плечах."
c "Если они решили самоуничтожиться, услышав, что находятся в видеоигре, то у них уже была предрасположенность."
c "Они просто увидели сайт культа и БАЦ! Сработало подтверждающее искажение."
c "Им нужен был мотив, и они его получили."
show charles squint
c "Я бы никогда не покончил с собой только из-за какой-то крипипасты из Интернета."
c "Для этого нужно что-то большее. Например... смерть Матери."
show charles smile5
c "Или ухудшение моего здоровья до такой степени, что я начну причинять вред другим. Тогда я..."
show anri anxious
h "Э-эй, прекрати."
show charles neutral
c "А. Прости."
show charles worried
c "Я не думаю, что полностью прав."
c "Обстоятельства у каждого свои. Я это знаю."
show charles worried
c "Я просто беспокоюсь за него."
c "Зная Винсента, он никогда не заговорит о себе."
c "Что меня устраивает, если он этого хочет."
c "Но если я продолжу это игнорировать, что если он... что если..."

scene bg childrenlaughing
with dissolve
narrator2 "Я думаю о беге по полю. Дети смеются, освещённые солнцем."

x "«Такие люди долго не живут.»"

scene bg cafe
with dissolve
show charles worried2 at right
c "..."
show anri disbelief2 at left
h "Ладно. Я поняла."
show anri sympathetic
h "Поговори с ним, когда представится возможность, хорошо?"
show charles neutral
h "Уверена, вы вдвоём что-нибудь придумаете."

scene bg black

narrator2 "Я провожаю Анри домой и машу ей на прощание."
narrator2 "Что мне сказать Винсенту, когда я увижу его в следующий раз?"
narrator2 "Что бы я ни сказал, я боюсь услышать его ответ."


# [College] Graduation

scene 30
with dissolve
$ renpy.pause(3.0)
scene bg schoolgrad
with dissolve

narrator2 "Наконец наступает день выпуска. Как быстро летит время."

show anri3 smile at left
h "Чарли! Сюда!"
show charles3 squint at right
c "Кто...?"
show anri3 annoyed
h "Алло-о, ты что, правда меня не узнаёшь?"
show charles3 smile2
c "Мне кажется, ты постарела на девять лет—"
with vpunch
show charles3 smile3
c "ОЙ! Ладно, ладно, на семь—"
with hpunch
c "Пожалуйста, перестань меня пинать, мисс Уорхол."
show anri3 smile
h "Я знаю, что выгляжу хорошо. Ты тоже."
show charles3 troubled
c "Я выгляжу как мой отец."
show anri3 neutral
h "И ты это ненавидишь?"
show charles3 lookaway
c "Я уже не знаю."
c "Главное, что Матери лучше."

show charles3 neutral
narrator2 "Анри гладит меня по голове."
show anri3 smile
h "Ладно. Постарайся сегодня повеселиться."
show charles3 smile
c "Спасибо. Ты тоже."
hide charles3 smile
hide anri3 smile

scene bg corridor
with dissolve

narrator2 "Я ищу Винсента в толпе."
narrator2 "Он разговаривает с одним из наших учителей, весь в улыбках, как обычно."
narrator2 "Я присоединяюсь как его тень."

show vincent2 smile2 at left
v "Эйлер."
v "Ты выглядишь иначе."
show charles3 neutral at right
c "Ты выглядишь уставшим."
show vincent2 smile3
v "Хаха! Правда?"
v "Ну, полагаю, я не очень люблю длинные церемонии."
show vincent2 smile
v "Мисс Уорхол не с тобой?"
show charles3 smile
c "Она участвует в фотосессии с другими девочками."
show charles3 smile2
c "Я сбежал, как только увидел камеру."

narrator2 "Винсент смеётся, явно позабавленный."
c "К тому же в этом костюме слишком душно."
show vincent2 smile2
v "Соглашусь."
v "Но мы ничего не можем с этим поделать, верно?"
show charles3 smile2
c "Ага. Я просто хочу, чтобы это скорее закончилось."

scene bg banquet
with dissolve

narrator2 "К тому времени, как мы добираемся до арендованного конференц-зала, уже вечер."

narrator2 "Банкет меня не интересует, но я уже за него заплатил, так что набиваю живот случайными закусками."
narrator2 "Винсент препарирует приготовленную на пару морковь с точностью хирурга за соседним столом."
narrator2 "Ему, похоже, скучно."
narrator2 "В тот момент, когда я решаю к нему подойти, он уже беседует с кем-то другим."
narrator2 "Жаль."

narrator2 "Я решаю поискать Анри и нахожу её окружённой девочками этажом ниже."
narrator2 "Она выглядит так, будто веселится, так что я оставляю её в покое."

narrator2 "До меня доходит, что из всех в классе мне удалось сойтись хоть сколько-нибудь по-дружески лишь с двумя."
narrator2 "С остальными мне на самом деле не о чем разговаривать."
narrator2 "Разве что о домашнем задании."
narrator2 "Может, оно и к лучшему, если мы все забудем имена друг друга, когда разойдёмся по разным дорогам."

narrator2 "Краем глаза я вижу, как Винсент покидает зал."

show charles3 neutral at right
c "Уходишь?"
show vincent2 smile at left
v "Просто прогуляюсь на улице."
v "Здесь немного шумно."
c "О. Хорошо."

narrator2 "Похоже, он не собирается возвращаться."

show charles3 smile2
c "Тогда до встречи."
show vincent2 smile2
v "До встречи."
hide charles3 smile2
hide vincent2 smile2

narrator2 "{i}Чёрт, его пальто всё ещё здесь.{/i}"

scene bg outsidegrad
with wiperight

narrator2 "Когда я выбегаю из здания, Винсента нигде не видно."
narrator2 "Я немного бегу к главной дороге, пока не замечаю знакомый силуэт."
show chase1 at appearbottomleft
with dissolve
show chase2 at appearright
with dissolve
c "Феннелл! Подожди. Твоё пальто..."
hide chase1
hide chase2

show vincent2 smile2 at left
v "А, спасибо. Не стоило бежать."
v "Я бы вернулся за ним позже."

show charles3 squint at right
c "..."
show charles3 lookaway
c "Не похоже было, что вернёшься."

narrator2 "Винсент прикрывает рот рукой, скрывая проступающие эмоции."

show vincent2 smile3
v "Хаха, правда?"

c "..."
show charles3 lookdown2
c "Не против, если я немного пройдусь с тобой?"

show vincent2 neutral
v "..."

show vincent2 smile2
v "Конечно."
hide charles3 lookdown2
hide vincent2 smile2

narrator2 "Мы идём в тишине."
narrator2 "В голове слишком много всего, но я не могу облечь ничего из этого в слова."

narrator2 "Каким-то образом мы сбежали с выпускного вечера, даже не планируя этого."
narrator2 "Я всё равно не думаю, что сегодня кто-нибудь будет меня искать."

scene bg oldtown2
with dissolve

narrator2 "Мы добираемся до смотровой площадки на холме."
narrator2 "Это самая высокая точка Старого города."
narrator2 "Винсент слегка задыхается, выбившись из сил после подъёма по лестнице."

show vincentexcited at appearbottomleft
v "Здесь довольно высоко, не правда ли?"
show charles sick at appeartopright
c "Я не люблю высоту."

narrator2 "Всё это почему-то слишком знакомо. Мне дурно."

v "А мне нравится. Даже воздух здесь кажется чище."

narrator2 "Винсент перегибается через ограждение и вдыхает ночной воздух."

v "Быть выше всего."
v "Оставить весь шум и суету внизу."
v "Разве ты не чувствуешь то же самое?"
c "...нет."
c "Мне кажется, что я могу упасть в любую секунду."
v "Мм. Понятно."
hide charles sick
hide vincentexcited
show vincent notice at appearbottomleft
v "О... Ты в порядке?"
narrator2 "Я приседаю, голова идёт кругом."
narrator2 "Я не в порядке."
narrator2 "Будто мы уже были здесь раньше."
narrator2 "И всё же это не то же самое."

show charlesterrified at appeartopright
c "..."
c "Ты..."
c "Ты никогда не говоришь о том, что действительно важно, да?"
c "Вечно сплошные улыбки и громкие слова."
c "Говоришь, говоришь, говоришь, но ничто из сказанного тобой не имеет реального веса."
c "Меня тошнит от твоего улыбающегося лица."

v "Что—"
hide vincent notice
pause 0.5
show vincent smile at appearbottomleft
with dissolve
v "А. Понятно."
v "Мне сказать то, что ты хочешь услышать?"
v "Или соглашаться со всем, что ты говоришь, как ты всегда делаешь?"
narrator2 "{i}Ай.{/i}"
c "Мой характер тут ни при чём."
v "Разве?"
v "Я склонен думать, что ты такой же контролёр, как и я."
v "Как бы другие ни переживали за тебя, ты решаешь тащить всё на себе в одиночку."

narrator2 "{i}Это из-за того, какая у меня Мать{/i}."
hide charlesterrified
pause 0.2
show charles angry at appearright
with dissolve
c "Это потому, что я не хочу быть обузой!"
c "А для тебя всё дело в твоём имидже."
v "Но если бы я попросил о помощи, кто бы её оказал?"
v "Ты?"
show charles sick
with dissolve
c "По крайней мере, я бы выслушал то, что ты хочешь сказать."
c "Ты просто недостаточно мне доверяешь."
c "Ты не доверяешь {i}никому{/i}."

narrator2 "Глаза Винсента блестят льдом."

v "Единственный, кто видит в этом проблему, — это ты, Эйлер."
v "Ты не решение моих проблем."
v "Как и я не решение твоих, хотя тебе, похоже, кажется иначе."

narrator2 "Иглы и ножи."
narrator2 "Его слова пронзают насквозь, но я не дрогну."

c "...Я знаю."
c "И всё же я хочу тебя понять."
c "Не твоя вина, что я не понимаю."
c "Ты тот, на кого я всегда равнялся."
c "Ты мог то, чего не мог я, и находил нужные слова, чтобы влиять на других."
c "Всегда казалось, что твоё мнение имеет значение."

narrator2 "Я приседаю и смотрю в землю, внезапно смутившись."
pause 0.2
show charles earnest at appeartopright4
with dissolve
c "Я..."
c "Я думал, что не возражал бы потерять свою индивидуальность, если бы это означало поддаться твоему влиянию."

narrator2 "Взгляд Винсента становится рассеянным."

hide vincent smile
show vincentgaze at appearbottomleft
with dissolve
v "Я немного завидую. У меня нет никого такого."
v "Есть только я сам. Всегда был."
v "У меня нет примера для подражания, и мне трудно найти своё отражение в других людях."
v "Будто стоишь по другую сторону одностороннего зеркала."
v "Но я не считаю других ниже себя."
v "На самом деле я очень люблю людей."
v "Поэтому и пытаюсь показать это подходящими словами."
v "Языковые пароли. Как мы однажды обсуждали, помнишь?"
v "«{i}Друг{/i}», «{i}родственная душа{/i}», «{i}партнёр{/i}»... всё это очень легко сказать."
v "Разница лишь в том, что для других эти слова что-то значат, а для меня они звучат пусто."
v "Я никогда не чувствовал близости ни с кем."
v "Добрый, понимающий Винсент Феннелл не существовал, пока я его не создал."

scene bg black
with dissolve
narrator2 "Я вспоминаю Винсента в детском саду."
narrator2 "Эмоционально мёртвый ребёнок, собирающий вокруг себя толпу бесполезными безделушками из популярных шоу."
narrator2 "Единственный раз, когда он проявил эмоции, был тогда, когда он отрывал крылья тем муравьям, утверждая, что контролирует их."

narrator2 "Контроль."

narrator2 "Неужели всё дело в этом?"

scene bg oldtown
show charles3 squint at right
c "Ты... утверждаешь, что не имеешь в виду того, что говоришь."
c "Что твоя личность сфабрикована."
c "Не думаю, что ты полностью честен."
show vincent2 neutral at left
v "..."
show vincent2 smile3
v "Ты прав."
v "Я и это не имею в виду."

narrator2 "{i}Аргх, он невыносим{/i}."

show charles3 troubled
c "Ты—"
hide charles3 troubled
hide vincent2 smile3

narrator2 "Однако Винсент не смотрит на меня."
narrator2 "Его мысли где-то далеко."

show vincent hopeless1 at appearbottomleft
v "Будто между мной и остальными стена."
v "С самого детства."
v "Я пытался её пробить, стараясь быть тем, кем я не являюсь."
v "Но это бессмысленно."
v "Даже если я создаю видимость, что он существует, я не могу им стать."
v "В глубине души я, должно быть, всё тот же ребёнок, который смеялся над муравьями, которым он оторвал крылья."
show vincent hopeless2
v "...Только потому, что тогда единственный раз он почувствовал контроль над чьей-то жизнью."
v "Потому что у него не было контроля над своей собственной."
hide vincent

show charles3 squint at right
c "..."
c "И всё же..."
show charles3 troubled
c "Ты ведь старался изо всех сил, разве нет?"
c "Все эти разговоры про «тихое место», эти синяки..."
v "..."
show charles3 lookaway
c "Мне кажется, уже достаточно очевидно, что тот, с кем ты живёшь, он тебя..."
narrator2 "Я запинаюсь на собственных словах."
c "...Они не хорошо с тобой обращаются."
show charles3 troubled
c "Винсент, которого я помню, был пустой оболочкой."
c "Будто тебя физически вообще не было."
c "И всё же со временем ты смог вернуть контроль над своей жизнью."
c "Ты не стал тем, на кого другие равняются, за одну ночь."
c "Ты усердно трудился ради этого."
show charles3 squint
c "Потому что тебе не всё равно."
show vincent2 blank at left
v "..."
v "Это всего лишь жизненная история, которую ты для меня выстроил."
v "Там нет ничего столь красивого."
v "Я не могу гордиться тем, что я лицемер."
show charles3 lookaway
c "Ты предпочёл бы диссоциировать до конца жизни?"
v "Я и этого не хочу."
show vincent2 smile
v "Оба выбора неверны."

hide vincent2 smile
hide charles3 lookaway

show death at center
v "Для меня просто нет надежды, не так ли?"
c "...!"
hide death
pause 0.3
show confession at appearright
with dissolve
v "Эта жизнь..."
v "Я уже пытался положить ей конец."
v "Месяц назад."
show charles shock at appearleft
with dissolve
narrator2 "{i}Что...?{/i}"
v "Я не придал этому большого значения."
v "Это было то, что, как я знал, случится рано или поздно."
v "Естественно."
v "Но в итоге я не довёл дело до конца."
v "Я подумал: «А, я же ещё не вернул тетрадь»."
v "Я должен был покончить со всем."
v "Из-за такой нелепой причины я этого не сделал."
hide charles shock
hide confession
narrator2 "Глаза начинает щипать, но слёзы не идут."

show charlesbreakdown1 at appearleft1
with dissolve
c "Я..."
c "Я, может, и ничтожен, и, откровенно говоря, скучен..."
c "Но я сделаю всё возможное, чтобы стать тем, кого ты сможешь считать равным себе."

narrator2 "{i}Чтобы ты не чувствовал себя так одиноко.{/i}"

show charlesbreakdown2 at appearright1
with dissolve
c "Я продолжу стараться изо всех сил, так что..."
c "Так что ты... так что я..."

hide charlesbreakdown2
hide charlesbreakdown1

narrator2 "Краем глаза я вижу, как Винсент приседает рядом со мной. Кладёт руку мне на плечо."
narrator2 "«{i}Не надрывайся{/i}, — говорит он, его взгляд остаётся застывшим. — {i}Ты и так делаешь достаточно.{/i}»"
narrator2 "Пустые слова и шаблонные фразы."
narrator2 "Никто из нас не может найти утешения в словах другого."
narrator2 "Никто из нас не знает, что делать."

c "«{i}Я хочу, чтобы ты жил{/i}», — выдавливаю я, обращаясь не к трупу, не к воображаемому образу, не к пустой оболочке, а к самому Винсенту Феннеллу."
narrator2 "История повторяется."
narrator2 "Я не вижу его лица."

pause 1

narrator2 "«{i}Понятно{/i}», — просто говорит Винсент."
narrator2 "Ни слёз, ни удивления."
narrator2 "Таков Винсент Феннелл."
narrator2 "И всё же его слова прозвучали почти благодарно."

narrator2 "Винсент поднимается и протягивает мне руку."

show graduation
with dissolve
v "Поздравляю с выпуском, Чарльз."

show graduation2
narrator2 "Я тянусь и принимаю его руку."
pause 0.5
narrator2 "{i}Будущее всё ещё неопределённо.{/i}"
narrator2 "{i}И всё же мне кажется, что сегодня ночью я смогу уснуть.{/i}"

scene bg white
with dissolve

narrator2 "Восходит солнце."
pause 0.5
narrator2 "Наступил новый день."

pause 1
scene theend
with dissolve
$ renpy.pause(5.0)

scene credits1
with dissolve
$ renpy.pause(5.0)

scene credits2
with dissolve
$ renpy.pause(5.0)

scene credits3
with dissolve
$ renpy.pause(5.0)

scene credits4
with dissolve
$ renpy.pause(5.0)


return
