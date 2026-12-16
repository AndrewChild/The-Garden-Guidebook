from dataStructure.Area import Area
from dataStructure.Subarea import Subarea
from dataStructure.Formation import Formation
from dataStructure.Route import Route
from dataStructure.Variation import Variation
from data.GB_Book import book


Area(name='Quartzville Creek',
     parent=book,
     description='About an hour further down the road from the main area there are a few interesting boulders '
                 'in a creek. Generally lower temperatures, free camping, and pleasant swimming holes make this '
                 'a nice mid summer spot. Unlike other areas documented in this book the subareas for this section are fairly spread out. See navigation instructions for each spot in the subarea descriptions.')
                 
                 
Subarea(name='Redneck Riviera',
        parent=book.areas['Quartzville Creek'],
        gps='44.570410945356336, -122.4060701729652',
        description='Redneck riviera is located on Quartzville road approximately 20.6 miles from highway 20. Park in '
                    'the gravel pull out on the creek side of the road. This '
                    'is a nice spot with good swimming access and a few established routes on both sides of the river. '
                    'The locals like to use this spot to pan for gold. Often they are friendly and willing '
                    'to share the space.')
Subarea(name='Old Miner\'s Camp',
        parent=book.areas['Quartzville Creek'],
        gps='44.58651338802075, -122.35033857932665',
        description='Located on Quartzville approximately 24.8 miles from highway 20, the old miner\'s camp is a '
                    'popular group campsite there are a few good sized boulders in the river. Only one boulder has '
                    'established lines on it. Park either at the camp day use area or on the side of the road '
                    'immediately above the Dab Rig boulder. Note: the dab rig boulder is typically underwater in the '
                    'rainy season.')
Formation(name='Pony Boy',
           parent=book.subareas['Redneck Riviera'],
           gps='44.57298, -122.40436',
           format_options=['suppress_gps'],
           description='A small boulder sits on the far bank of the river upriver from the parking.')
Formation(name='Monorail',
           parent=book.subareas['Redneck Riviera'],
           gps='44.57201, -122.40510',
           format_options=['suppress_gps'],
           description='Low boulder just below the parking area with an obvious sharp lip that spans the entire downhill face.',)
Formation(name='Yo Mamma Boulder',
           parent=book.subareas['Redneck Riviera'],
           gps='44.57000, -122.40592',
           format_options=['suppress_gps'],
           description='Yo Mamma is bigger than any of the other boulders in this area. Look for it across the river and downstream from the parking.')
Formation(name='Moss Boss',
           parent=book.subareas['Redneck Riviera'],
           gps='44.56925, -122.40622',
           format_options=['suppress_gps'],
           description='A large mossy boulder on the roadside of the river and downstream of the parking area.')
Formation(name='The 4.5',
           parent=book.subareas['Redneck Riviera'],
           gps='44.56850, -122.40598',
           format_options=['suppress_gps'],
           description='Located on the river downstream and across the river from the parking. look for a clean "4.5° overhanging" face pointing downhill.')
Formation(name='The Dab Rig',
           gps='44.58647, -122.35019',
           format_options=['suppress_gps'],
           parent=book.subareas['Old Miner\'s Camp'],
           description='')
           
           
Route(name='Pony Boy',
      parent=book.formations['Pony Boy'],
      grade=2, 
      rating=0,
      description='Sit start with hands matched in a juggy pocket on the overhanging face of the boulder. Climbing '
                  'this thing is probably not worth getting your pads wet.')
Route(name='Monorail',
      parent=book.formations['Monorail'],
      grade=8, 
      rating=3,
      FA='Zachary Radke',
      description='Start on the far right and traverse left along the lip. Topping in a shallow divot on the center left of the boulder.') 
Route(name='Deliverance',
      parent=book.formations['Monorail'],
      grade=6,
      rating=2,
      FA='Nick Scarpelli',
      description='Sit start and climb the steep roof starting with a left hand side pull and right hand on an obvious ripple in the right facing rib. Top as for Monorail.') 
Route(name='Ugly Face',
      parent=book.formations['Yo Mamma Boulder'],
      grade=0, 
      serious=1,
      rating=1,
      description='Stand start on the left side of the west face of the boulder. This is also the down climb.')
Route(name='Binding of Isaac',
      parent=book.formations['Yo Mamma Boulder'],
      grade=2, 
      serious=1,
      rating=2,
      description='Stand start with a left hand side pull about 5\' left of Ugly face.')
Route(name='Moss Boss',
      parent=book.formations['Moss Boss'],
      grade=3, 
      FA='Nick Koch',
      rating=1,
      description='Believe it or not a route has been established and climbed on this dirty choss pile. Stand start on big holds on the river face and trend up and right finishing half way up the upstream face of the boulder. A direct finish is certainly possible too.') 
Route(name='Chicken Tendies',
      parent=book.formations['The 4.5'],
      grade=1, 
      rating=1,
      description='Stand start with hands matched on a good crimp rail on the left side of the boulder. Climb straight up.')
Route(name='Teenage Libertarians',
      parent=book.formations['The 4.5'],
      grade=4, 
      rating=3,
      FA='Nick Koch',
      description='Start as for chicken tendies but traverse right and ascend the center of the face toping at the tallest part of the boulder.')
Route(name='Falcon\'s Reach',
      parent=book.formations['The 4.5'],
      grade=3, 
      rating=1,
      description='Squat start on a juggy edge. Climb straight up.')
Route(name='Unsalted Almonds',
      parent=book.formations['The Dab Rig'],
      grade=8,
      FA='Griffin Thoms',
      grade_unconfirmed=True,
      description='Sit start straddling the right arête with left hand on a diagonal edge and right hand on a sloper. Climb up and left across the well featured face.')
Route(name='Dank Commander',
      parent=book.formations['The Dab Rig'],
      grade=4,
      FA='Griffin Thoms',
      grade_unconfirmed=True,
      description='Start as for Unsalted Almonds, but go straight up.')
Variation(name='Mondorail',
          item_id='Monorail Extension Project',
          grade=10,
          rating=3,
          FA='Zachary Radke',
          parent=book.routes['Monorail'],
          description='Climb Monorail and ride the lip the whole way across the boulder.') 
Variation(name='Trivial Solution',
          grade=0,
          rating=1,
          parent=book.routes['Monorail'],
          description='Start as for Monorail but climb straight up.') 
Variation(name='Deliverance Low Start Project',
          item_id='Deliverance Low',
          grade='?',
          parent=book.routes['Deliverance'],
          description='Logical start all the way at the bottom of the right facing rib. Link into the Mondorail for maximal points.') 
Variation(name='Sunk in the Mist',
          item_id='Deliverance Low',
          grade=10,
          parent=book.routes['Deliverance'],
          description='Start as for Deliverance end on Mondorail.') 
Variation(name='Step on my Beard',
          grade='4',
          rating=3,
          FA='Andrew Child',
          parent=book.routes['Teenage Libertarians'],
          description='Start as for Teenage Libertarians but continue to the right using holds in a right facing rib to reach the top.') 
      

if __name__ == '__main__':
    sys.exit()