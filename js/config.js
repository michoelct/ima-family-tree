/* Settings for this family tree. Change these, nothing else, to reuse the app. */
window.FT_CONFIG = {
  title: "Ima's Family Tree",
  subtitle: "Shulamit Feder · 5 generations",
  eventName: "Ima's birthday",

  // The Google Sheet (shared as "Anyone with the link can view")
  sheetId: '1DeBbOGA-jSEWTtL0OyHcoONSw_z4i_q-KHFWfdpuVfU',
  familyGid: 1,   // the Family_Tree tab
  friendsGid: 2,  // the Ima_Friends tab

  rootName: 'Shulamit Feder',   // the person the tree grows from
  rootTitle: 'Ima',             // what everyone calls her
  childOrder: ['Malca', 'Eli', 'Moish', 'Sara'],
  sameColour: { Moish: 'Eli' },   // Moish in Eli's colour: Ima's two sons share the Feder name, so Moish does not stand alone   // Ima's children in age order, oldest first: every view but the Sun
  // The order of the children inside each family, oldest first: [the family (a path down from one of Ima's
  // children), [its children]]. A name that cannot be found shows under Data check on the organiser page.
  familyOrder: [
    ['Malca', ['Esther Rochel', 'Devora', 'Shoni', 'Mindy', 'Michoel', 'Leah', 'Sruly', 'Dovy']],
    ['Eli', ['Rochella', 'Dovy', 'Yossi', 'Esti']],   // Yossi before Esti on purpose, so he is not on his own at the end
    ['Sara', ['Mordy', 'Tzvi', 'Michoel', 'Yehudis', 'ET', 'Dovid']],
    ['Sara > Michoel', ['Naomi', 'Toss', 'Groovy', 'Rivki', 'YA YA', 'Simcha']],
    ['Malca > Esther Rochel', ['Shaindy', 'Shiffi', 'Laila', 'Sarala', 'Aliza', 'Adina', 'Avi', 'Rosie']],
    ['Malca > Esther Rochel > Shaindy', ['Chaya', 'Eliezer']],
    ['Malca > Esther Rochel > Shiffi', ['Moshe', 'Aliza', 'Simcha']],
    ['Malca > Esther Rochel > Laila', ['Ari', 'Bella']],
    ['Malca > Esther Rochel > Sarala', ['Becca']],
    ['Malca > Esther Rochel > Aliza', ['Dovid']],
    ['Malca > Devora', ['Faige', 'Mimi', 'Esther', 'Kelly', 'Avi', 'Aliza']],
    ['Malca > Devora > Faige', ['Lea', 'Dalia', 'Eitan']],
    ['Malca > Devora > Mimi', ['Yosef Ariel']],
    ['Malca > Devora > Esther', ['Moshe', 'Dov']],
    ['Malca > Shoni', ['Shragie', 'Ari', 'Faigy', 'Sarala']],
    ['Malca > Leah', ['Shay', 'Sara', 'Avi', 'Dina', 'Simcha']],
    ['Malca > Sruly', ['Esther', 'Shainy', 'Avi', 'Simcha']],
    ['Malca > Dovy', ['Ezra', 'Simcha', 'Binyamin', 'Shaindy', 'Shimmy', 'Chaya']],
    ['Malca > Michoel', ['Leba', 'Binyamin', 'Avrahom', 'Zevi', 'Simcha']],   // Chully & Aviva
    ['Malca > Mindy', ['Avrumi', 'Aryeh', 'Rikki', 'Shaindy', 'Pinny']],
    ['Malca > Mindy > Avrumi', ['Menachem']],
    ['Malca > Mindy > Aryeh', ['Binyomin']],
    ['Malca > Mindy > Rikki', ['Menachem']],
  ],
  centerFamily: '',             // a child whose family sits in the middle of the chart and the tree opens on (empty = age order, opens on Ima)
  sunTop: 'Moish',              // this child sits at the top (12 o'clock) of the Sun view

  // How often an open page checks the sheet for new rows (seconds)
  refreshSeconds: 45,

  // The public address of the app — put inside every QR code.
  // Leave empty to use the address the page is opened from.
  appUrl: 'https://michoelct.github.io/ima-family-tree/',

  // The newspaper-style name badges (they match the newspaper birthday cake).
  // Leave date empty to leave it off the badge.
  newspaper: {
    masthead: 'The Ima Family Journal',
    volume: 'Vol. I',
    edition: 'Special Birthday Edition',
    date: 'Sunday, December 6, 2026',
    occasion: 'Second day of Chanukah',
    ribbon: 'Happy Birthday, Ima!'
  },

  // Corrections to sheet rows, by Person ID — used where the sheet says something we know is wrong.
  // Once the sheet itself is fixed these change nothing and can be deleted.
  corrections: {
    // Faige Jeidel is Devorah Friedman's daughter (married to Yaakov), not Malca & Heshy's
    'FAM-098': { parent1: 'Zev Aryeh Friedman', parent2: 'Devorah Friedman' },
    // Shaindy & Shmuli's daughter is called Chaya: in the sheet her nickname sits at the end of the full name and the badge column is empty
    'FAM-078': { name: 'Ruchama Chaya Fruma Zlotowitz', badge: 'Chaya' }
  },

  // People who are not in the sheet (yet). A row in the sheet with the same
  // name replaces the entry here automatically.
  extras: [
    { name: 'Simcha Feder z"l', badge: 'Aba', spouse: 'Shulamit Feder', gen: 1 },
    { name: 'Chana Malca Fass', badge: 'Malca', parent1: 'Shulamit Feder', parent2: 'Simcha Feder z"l', spouse: 'Menachem Tzvi Fass', gen: 2 },
    // Dovid & Malka's new baby, born 2 Dec 2026 - no name yet. Change name + badge once he is named (or add him to the sheet).
    { name: "Baby Boy Chaimovitz", badge: "IT'S A BOY", parent1: 'Malka Chaimovitz', parent2: 'Dovid Aharon Chaimovitz', gen: 4, sex: 'm' }
  ]
};
