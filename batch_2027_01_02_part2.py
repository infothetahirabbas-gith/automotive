# Daily articles, 2 Jan 2027 Batch B, part 2 of the batch.
# No fabricated specs, prices, ratings, statistics or road test claims. Em dash count 0.
def px(i): return f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w=1200"
PART=[
dict(title="How to Read Tyre Sidewall Markings: Size, Load and Speed",
 cat="tires-wheels-brakes", sub="Tire Buying Guides", typ="buying", date="2027-01-02",
 dek="A sidewall code such as 205/55 R16 91V gives width, profile, rim size, load capacity and speed rating. The DOT code adds the week and year the tyre was made.",
 img=px(16685597), alt="Close-up of a car tyre sidewall showing raised lettering and a DOT date code in an oval", credit="Photo from Pexels",
 intro="Read a tyre sidewall from left to right. In 205/55 R16 91V, 205 is the width in millimetres, 55 is the sidewall height as a percentage of that width, R means radial construction, and 16 is the rim diameter in inches. The 91 is a load index code, and V is a speed symbol. Spelling follows the market: tyre in the United Kingdom, Europe and Australia, tire in the United States and Canada. The code itself works the same way in each place. This guide uses kilograms and pounds, and kilometres per hour and miles per hour, so you can check a marking in either system.",
 sections=[
 ("Decode 205/55 R16 91V at a glance",
  "<p>Every part of the marking answers a different question. The table below decodes one common size. Your own size may differ, but the order stays the same on most passenger cars.</p>"
  "<div class=\"table-wrap\"><table><caption>Tyre sidewall marking 205/55 R16 91V decoded part by part</caption>"
  "<thead><tr><th scope=\"col\">Marking</th><th scope=\"col\">Meaning</th><th scope=\"col\">In this example</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">205</th><td>Nominal section width</td><td>205 mm, about 8.1 inches</td></tr>"
  "<tr><th scope=\"row\">55</th><td>Aspect ratio, sidewall height as a share of width</td><td>55 percent of 205 mm</td></tr>"
  "<tr><th scope=\"row\">R</th><td>Radial construction</td><td>Radial, as on almost all modern cars</td></tr>"
  "<tr><th scope=\"row\">16</th><td>Rim diameter the tyre fits</td><td>16 inches</td></tr>"
  "<tr><th scope=\"row\">91</th><td>Load index code for one tyre</td><td>615 kg, or 1,356 lb, per tyre</td></tr>"
  "<tr><th scope=\"row\">V</th><td>Speed symbol</td><td>240 km/h, or 149 mph, category</td></tr>"
  "</tbody></table></div>"
  "<p>A letter before the width adds context in some markets. P means a passenger tyre in the United States system. LT means light truck. T means a temporary spare. Many tyres sold in the United Kingdom and Europe carry no leading letter. That absence is normal, not missing information.</p>"),
 ("Width, profile and rim: the worked example",
  "<p>The first number is not tread width. It is the nominal section width, measured from sidewall to sidewall on a specified measuring rim. Fit the tyre on a wider or narrower rim and the real width changes a little. The second number confuses many buyers. It is a percentage, not a height in millimetres.</p>"
  "<h3>Sidewall height arithmetic, example marking</h3>"
  "<p>Take 205/55 R16 as the example. Multiply the width by the aspect ratio: 205 times 0.55 equals 112.75 mm. That is the nominal sidewall height, about 4.44 inches. The rim adds 16 times 25.4, which equals 406.4 mm. Overall nominal diameter is 406.4 plus two sidewalls of 112.75 mm, which equals 631.9 mm, about 24.9 inches.</p>"
  "<p>This maths explains a common trap. Two tyres can both be 55 profile yet have different sidewall heights. A wider tyre at 55 percent stands taller than a narrow tyre at 55 percent. Overall diameter also affects speedometer reading, gearing and clearance. That is why replacement sizes should stay close to the maker approved diameter. A tyre specialist can check approved alternatives for your exact car.</p>"),
 ("Load index: a code, not a weight",
  "<p>The number after the rim size is the load index. It looks like a weight, but it is only a code. You must look it up in the standard table. Load index 91 means one tyre can carry up to 615 kg, or 1,356 lb, at its specified pressure. Four tyres do not simply give four times that figure in practice. Axle limits, vehicle weight distribution and pressure all matter.</p>"
  "<div class=\"table-wrap\"><table><caption>Selected standard load index values for passenger car tyres</caption>"
  "<thead><tr><th scope=\"col\">Load index</th><th scope=\"col\">Maximum load per tyre, kg</th><th scope=\"col\">Maximum load per tyre, lb</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">87</th><td>545 kg</td><td>1,202 lb</td></tr>"
  "<tr><th scope=\"row\">91</th><td>615 kg</td><td>1,356 lb</td></tr>"
  "<tr><th scope=\"row\">94</th><td>670 kg</td><td>1,477 lb</td></tr>"
  "<tr><th scope=\"row\">98</th><td>750 kg</td><td>1,653 lb</td></tr>"
  "<tr><th scope=\"row\">102</th><td>850 kg</td><td>1,874 lb</td></tr>"
  "</tbody></table></div>"
  "<p>Never fit a lower load index than the vehicle maker specifies. The correct figure sits in the handbook and often on the door placard. A higher load index can be acceptable, but only in the correct size and construction. Vans often carry a C after the rim size and two load numbers, such as 109/107. The first figure is for single wheels. The second is for twin wheels. Our <a href=\"/articles/understanding-tire-pressure/\">tyre pressure guide</a> explains why load capacity depends on correct inflation.</p>"),
 ("Speed symbol: capability, not a target",
  "<p>The final letter is the speed symbol. It states the speed category the tyre was tested for, when correctly inflated and not overloaded. It is never a safe road speed, and it never overrides a legal limit. H sits between U and V, out of alphabetical order. That quirk catches out many buyers.</p>"
  "<div class=\"table-wrap\"><table><caption>Common tyre speed symbols and their standard speed categories</caption>"
  "<thead><tr><th scope=\"col\">Speed symbol</th><th scope=\"col\">Category, km/h</th><th scope=\"col\">Category, mph</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">Q</th><td>160 km/h</td><td>99 mph</td></tr>"
  "<tr><th scope=\"row\">R</th><td>170 km/h</td><td>106 mph</td></tr>"
  "<tr><th scope=\"row\">S</th><td>180 km/h</td><td>112 mph</td></tr>"
  "<tr><th scope=\"row\">T</th><td>190 km/h</td><td>118 mph</td></tr>"
  "<tr><th scope=\"row\">H</th><td>210 km/h</td><td>130 mph</td></tr>"
  "<tr><th scope=\"row\">V</th><td>240 km/h</td><td>149 mph</td></tr>"
  "<tr><th scope=\"row\">W</th><td>270 km/h</td><td>168 mph</td></tr>"
  "<tr><th scope=\"row\">Y</th><td>300 km/h</td><td>186 mph</td></tr>"
  "</tbody></table></div>"
  "<p>Match or exceed the speed symbol your handbook specifies, unless the maker gives a written winter tyre exception. Some winter tyres carry a lower symbol by design. In that case, follow the handbook and any speed warning rules in your country. Do not guess.</p>"),
 ("DOT date code: how old is the tyre?",
  "<p>Look for the letters DOT on the sidewall. The characters after DOT identify the factory and the tyre type. The last four digits give the manufacture date. The first two digits are the week. The last two are the year. A code ending in 2324 means week 23 of 2024. A code ending in 0816 means week 8 of 2016.</p>"
  "<p>The full code may appear on only one sidewall. If you see a partial code with no date, check the other side. It may face inward on the car, so a torch and a phone photo help. Never crawl under a car to read it. Ask a tyre fitter to check during a service instead.</p>"
  "<p>Date alone does not prove condition. Storage, heat, sunlight, damage and tread depth all matter. Some vehicle and tyre makers advise replacement at six to ten years old, whatever the tread looks like. Treat an old spare with the same caution. Our <a href=\"/articles/when-should-you-replace-your-tires/\">when to replace tyres guide</a> covers age, cracking and tread together.</p>"),
 ("XL, run-flat and winter markings",
  "<p>XL means extra load. An XL tyre carries more load than a standard tyre of the same size, at a higher specified pressure. Older tyres may say REINF or Reinforced instead. If your car came with XL tyres, replace them with XL or an approved equivalent. XL does not mean puncture proof, and it does not mean run-flat.</p>"
  "<p>Run-flat tyres use maker codes, not one universal mark. Examples include RFT, ROF, ZP, EMT and SSR. Some sizes place RF in the construction position, as in 225/45 RF18. A run-flat lets you drive a limited distance after pressure loss, within the maker limits. It needs a working tyre pressure monitoring system. Never mix run-flat and normal tyres without maker approval.</p>"
  "<p>Winter marks need care too. M+S means mud and snow tread design. It is not, by itself, a passed winter performance test. The three-peak mountain snowflake symbol shows the tyre passed a standard snow traction test. Directional tyres carry a rotation arrow. Asymmetric tyres carry OUTSIDE and INSIDE marks. Fit those the wrong way and wet grip can suffer. Our <a href=\"/articles/all-season-vs-winter-vs-summer-tyres-which-do-you-need/\">seasonal tyre guide</a> compares the three main types.</p>"),
 ("Buy the marking your car actually needs",
  "<p>Start from the car, not from the tyre already fitted. A previous owner may have changed sizes. Check the handbook and the door placard for size, load index and speed symbol. In the United States, that placard sits on the driver door jamb. In the United Kingdom and Europe, check the handbook and fuel flap or door pillar labels.</p>"
  "<p>Also ignore one tempting number. Maximum pressure moulded on the sidewall is a limit for the tyre, not your fill pressure. Your fill pressure comes from the vehicle placard, for your load and speed. Sidewall maximum load works the same way. It describes the tyre limit, not your car limit.</p>"
  "<p>Photograph all four sidewalls before you order. Read the full code aloud to the fitter, including XL or run-flat marks. Check the DOT dates on the new tyres before fitting. If any marking is unclear, or the size differs from the handbook, stop and ask a qualified tyre professional. Checked against tyre marking guides citing ADAC and Michelin tables, and United States DOT date code guidance, on 2 January 2027.</p>"),
 ],
 checklist=["Photograph each sidewall and read the full size code","Confirm size, load index and speed symbol in the handbook","Check the DOT date code on both sidewalls if needed","Note XL, run-flat, M+S or snowflake markings before ordering","Use placard pressure, never sidewall maximum pressure","Match rotation arrows and OUTSIDE marks when fitting","Ask a tyre professional if any marking differs from the handbook"],
 faqs=[("What does 205/55 R16 91V mean?","It means a 205 mm wide radial tyre with a 55 percent aspect ratio, for a 16 inch rim. The 91 load index equals 615 kg per tyre. The V speed symbol is the 240 km/h, or 149 mph, category."),
 ("How do I find the tyre manufacture date?","Find DOT on the sidewall and read the last four digits. The first two digits are the week and the last two are the year. For example, 2324 means week 23 of 2024. Check both sidewalls if needed."),
 ("Can I fit a higher load index or speed rating?","Often yes, in the correct size, but never fit lower than the handbook specifies. Higher ratings can change ride and cost. Confirm approved fitments with the vehicle maker or a tyre professional."),
 ("What does XL mean on a tyre?","XL means extra load. The tyre carries more load than a standard tyre of the same size at its specified higher pressure. It does not mean run-flat or puncture proof."),
 ("How do I know if a tyre is run-flat?","Look for a maker code such as RFT, ROF, ZP, EMT or SSR, or RF in the size. There is no single universal mark. Check the handbook, because run-flats need pressure monitoring and maker approval."),
 ("Is the sidewall maximum pressure my fill pressure?","No. Sidewall maximum pressure is the tyre limit. Your fill pressure comes from the vehicle placard or handbook, based on load. Overinflation and underinflation both harm grip, wear and safety.")],
 sources=[("BAS Felgentechnik: Reading tyre markings, DOT number and indices","https://www.basfelgentechnik.de/en/ratgeber/reifenkennzeichnung"),("WheelSignal: How to read a tire sidewall","https://wheelsignal.com/blog/how-to-read-a-tire-sidewall"),("TireShopper: How to read a tire sidewall, size and ratings","https://tireshopper.com/guides/how-to-read-a-tire-sidewall"),("Ironclad Tyres: What the numbers on a tyre sidewall mean","https://ironcladtyres.co.uk/guides/tyre-sidewall-numbers")],
 internal=[("Tires, Wheels and Brakes hub","/tires-wheels-brakes/"),("Tire Buying Guides hub","/tires-wheels-brakes/tire-buying-guides/"),("Understanding tire pressure","/articles/understanding-tire-pressure/"),("When should you replace your tires?","/articles/when-should-you-replace-your-tires/"),("All-season vs winter vs summer tyres","/articles/all-season-vs-winter-vs-summer-tyres-which-do-you-need/")],
 seo_title="How to Read Tyre Sidewall Markings",
 meta="Read tyre sidewall markings with confidence: size, load index, speed symbol, DOT date code, XL and run-flat codes, with tables and a worked example."),
dict(title="Car Brand Reliability Rankings: How to Read Them Properly",
 cat="brands", sub="Toyota", typ="buying", date="2027-01-02",
 dek="A brand reliability ranking averages many models, years and owners. Read the survey method first: who was asked, how old the cars were, and how faults were weighted.",
 img=px(3856435), alt="Overhead view of many parked cars in neat rows, showing varied models and colours", credit="Photo from Pexels",
 intro="A car brand reliability ranking is an average, not a promise about one car. It blends many models, model years, engines and owners into one position. That makes it useful for shortlisting, and weak for judging a single used car. This guide explains three well known surveys: Consumer Reports and J.D. Power in the United States, and What Car? in the United Kingdom. Each asks different owners different questions. Once you see those differences, the tables stop looking contradictory. You can then use each ranking for what it actually measures.",
 sections=[
 ("What a brand ranking actually averages",
  "<p>A brand sells hatchbacks, SUVs, pickups and sports cars. Some share engines and electronics. Others share almost nothing. A brand score averages that mixed range. One weak model can pull the brand down. One strong, high volume model can lift it up.</p>"
  "<p>Age mix matters just as much. A ranking built on three year old cars says little about ten year old cars. A ranking built on new models predicts the future from recent history. Those are different claims. Read the age window before you read the position.</p>"
  "<p>Powertrain mix adds another layer. Petrol, diesel, hybrid, plug-in hybrid and electric models fail in different ways. A brand with many new plug-in models faces different risks from a brand with mature petrol models. The badge alone hides that split. Our <a href=\"/articles/how-to-research-a-car-brand-before-you-buy/\">guide to researching a car brand</a> shows how to move from badge to exact model.</p>"),
 ("Three surveys, three different questions",
  "<p>The table below compares the three surveys in this guide. Note the country, the car age and the measure. Never merge these tables into one super ranking. They count different things.</p>"
  "<div class=\"table-wrap\"><table><caption>Consumer Reports, J.D. Power and What Car? reliability surveys compared by method</caption>"
  "<thead><tr><th scope=\"col\">Survey</th><th scope=\"col\">Market and owners</th><th scope=\"col\">Cars covered</th><th scope=\"col\">Measure</th></tr></thead><tbody>"
  "<tr><th scope=\"row\">Consumer Reports</th><td>United States members, about 380,000 vehicles in the 2025 surveys</td><td>Many model years, problems in the previous 12 months</td><td>Predicted reliability, with serious trouble areas weighted more</td></tr>"
  "<tr><th scope=\"row\">J.D. Power Vehicle Dependability Study</th><td>United States original owners, 33,268 in the 2026 study</td><td>One model year, after three years of ownership</td><td>Problems per 100 vehicles, PP100, lower is better</td></tr>"
  "<tr><th scope=\"row\">What Car? Reliability Survey</th><td>United Kingdom owners, more than 20,000 in recent surveys</td><td>Age groups up to five years, and six to 20 years</td><td>Rating reflecting fault count, repair cost and time in the garage</td></tr>"
  "</tbody></table></div>"
  "<p>Consumer Reports asks members about serious problems in the previous 12 months, across up to 20 trouble spots. J.D. Power counts problems per 100 vehicles across 184 problem areas in nine categories. What Car? asks about faults, then factors in repair cost and days off the road. A phone pairing glitch and a gearbox failure do not weigh the same in every system.</p>"),
 ("Sample size: the quiet force behind the table",
  "<p>Big totals can hide small model samples. Consumer Reports says a typical vehicle has about 200 to 300 samples for each model year. That is solid for spotting patterns. It is still far from every car sold. When samples run small, surveys may use brand history or similar models. Some brands miss a table entirely for lack of data.</p>"
  "<p>Missing does not mean bad. It means the survey could not measure that brand fairly that year. Low volume and new brands face this problem often. Treat a blank as unknown, not as last place.</p>"
  "<p>Who answers also shapes results. Members and readers who join surveys may maintain cars differently from average owners. Original owners in a three year study differ from second or third owners of older cars. No survey removes that bias fully. Good surveys state their sample so you can judge it.</p>"),
 ("Age, model year and the redesign trap",
  "<p>Every ranking is a photograph of the past. J.D. Power dependability results describe cars bought three years earlier. If a brand fixed a fault last year, the table will not show it yet. If a brand launched a troubled new model last year, the table may not show that either.</p>"
  "<p>Redesigns break continuity. Consumer Reports averages recent model years for predicted reliability when a model has not changed much. A full redesign forces more reliance on brand history and similar models. That is a forecast, not a measurement. It can be wrong in either direction.</p>"
  "<p>Used buyers face the reverse problem. A strong new car score does not prove a nine year old example was maintained. Service history, recalls completed and condition matter more at that age. What Car? separates older cars into their own age group for this reason. Always match the survey age band to the car you may buy.</p>"),
 ("Fault weighting: trim rattle versus transmission",
  "<p>Not every fault costs the same. Consumer Reports weights major engine, transmission, cooling, drive system, electric motor and EV battery problems more heavily. Those faults can strand a car and empty a wallet. Trim and in-car electronics carry less weight in that system.</p>"
  "<p>J.D. Power counts problem areas more evenly in its PP100 headline. Infotainment has been its most problematic category in recent studies. That means a brand can score poorly on phone connection and voice control, yet have sound engines. Read the category split, not only the headline.</p>"
  "<p>What Car? takes a third path. Its rating reflects how much faults cost to fix and how long the car spent in the garage. A frequent but free warranty fix hurts less than a rare, costly failure. That suits owners who fear bills and downtime. Decide which fear matters most to you, then pick the survey that weights it.</p>"),
 ("Worked example: fault-rate maths, illustrative only",
  "<p>These numbers are illustrative. They are not results for any real brand. Suppose Brand A owners report 40 faults across 200 surveyed cars. Divide 40 by 200, then multiply by 100. That gives 20 faults per 100 cars. Suppose Brand B owners report 90 faults across 300 cars. That gives 30 faults per 100 cars. Brand A looks better on rate, even though both counts need context.</p>"
  "<p>Now test small samples. Add five extra fault reports to a sample of 50 cars. The rate jumps by 10 faults per 100 cars. Add the same five reports to 500 cars. The rate moves by only 1 per 100. Small samples swing hard. That is why one place in a table can mean very little.</p>"
  "<p>Severity can reverse the story again. Twenty cheap software faults may cost less than five gearbox failures. A rate without weighting, cost or downtime is only half the picture. Check what the survey counts before you celebrate or reject a brand.</p>"),
 ("Use the ranking, then judge the exact car",
  "<p>Start with the brand table to build a shortlist. Then drop to model, model year, engine and gearbox. Check that exact combination in owner surveys, recall records for your country, and service history. A strong brand can sell one weak model year. A weak brand can sell one durable model.</p>"
  "<p>Locality decides which table fits. United States surveys describe United States models, engines and warranties. United Kingdom surveys describe United Kingdom cars. The same badge may use different engines, software and service networks in each market. Never transfer a ranking across countries without checking specification.</p>"
  "<p>Finally, inspect the car in front of you. Cold start it. Test every screen and switch. Read the service book. Budget for tyres, brakes and scheduled work. Our <a href=\"/articles/how-long-term-car-reviews-work-and-what-they-reveal/\">long-term review guide</a> and <a href=\"/articles/how-to-read-a-professional-car-review/\">professional review guide</a> help you weigh the other evidence. Checked against Consumer Reports reliability FAQ, J.D. Power dependability study material and What Car? survey guidance on 2 January 2027. This article ranks no brand itself.</p>"),
 ],
 checklist=["Note the survey country, year and car age band first","Check sample size and whether any brand was not ranked","Read category splits, not only the headline position","Separate minor tech faults from major mechanical faults","Match the survey age band to the car you may buy","Drop from brand to exact model, year, engine and gearbox","Verify recalls, service history and condition on the real car"],
 faqs=[("Why do reliability rankings disagree with each other?","They ask different owners, about cars of different ages, and weight faults differently. Consumer Reports predicts from member reports. J.D. Power counts problems after three years. What Car? factors in repair cost and time off the road."),
 ("Does a top ranked brand guarantee a reliable car?","No. A brand score averages many models and years. One model year can still have known faults, and one neglected car can still fail. Judge the exact model and the exact car."),
 ("What does PP100 mean in J.D. Power results?","PP100 means problems per 100 vehicles. Lower is better. A score of 200 means owners reported an average of two problems per vehicle in the study window, across all counted problem areas."),
 ("Why is a brand missing from a reliability table?","Usually the survey lacked enough responses to measure it fairly. Missing means unknown, not worst. Low volume and new brands are affected most often."),
 ("Should I use a United States ranking to buy a car in the United Kingdom?","Only with great caution. Models, engines, software and warranties differ by market. Prefer a survey from your own country, then check the exact specification sold near you."),
 ("What matters more, brand rank or service history?","For a used car, service history and condition usually matter more. Brand rank helps you shortlist. Records, recalls completed and an inspection tell you about the car you will actually own.")],
 sources=[("Consumer Reports: Car reliability FAQ and survey method","https://consumerreports.org/cars/car-reliability-owner-satisfaction/consumer-reports-car-reliability-faq-a1099917197"),("J.D. Power: U.S. Vehicle Dependability Study press release","https://www.jdpower.com/business/press-releases/2023-us-vehicle-dependability-studyvds"),("What Car?: How we create the best news and advice, reliability survey","https://www.whatcar.com/news/how-we-create-the-best-news-and-advice/n26014"),("Design News: J.D. Power 2026 Vehicle Dependability Study findings","https://www.designnews.com/automotive-engineering/j-d-power-s-2026-most-dependable-cars")],
 internal=[("Brands and Manufacturers hub","/brands/"),("Toyota hub","/brands/toyota/"),("How to research a car brand before you buy","/articles/how-to-research-a-car-brand-before-you-buy/"),("How long-term car reviews work","/articles/how-long-term-car-reviews-work-and-what-they-reveal/"),("How to read a professional car review","/articles/how-to-read-a-professional-car-review/")],
 seo_title="Car Brand Reliability Rankings Explained",
 meta="Car brand reliability rankings explained: how Consumer Reports, J.D. Power and What Car? surveys differ, and how to use them to judge one exact model."),
]
