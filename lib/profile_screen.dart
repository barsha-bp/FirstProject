// import 'package:flutter/material.dart';
//
// class ProfileScreen extends StatefulWidget {
//   const ProfileScreen({super.key});
//
//   @override
//   State<ProfileScreen> createState() => _ProfileScreenState();
// }
//
// class _ProfileScreenState extends State<ProfileScreen> {
//   int selectedTab = 0;
//   int selectedBottomNav = 0;
//
//   final List<String> images = [
//     'assets/images/shinchan.webp',
//     'assets/images/shinchan3.webp',
//     'assets/images/Shinchan4.jpg',
//     'assets/images/Shinchan2.jpg',
//     'assets/images/shinchan3.webp',
//     'assets/images/Shinchan2.jpg',
//     'assets/images/shinchan.webp',
//     'assets/images/shinchan3.webp',
//     'assets/images/Shinchan4.jpg',
//   ];
//
//   @override
//   Widget build(BuildContext context) {
//     return Scaffold(
//       backgroundColor: Colors.white,
//
//       // ================= TOP + PROFILE + GRID =================
//       body: SafeArea(
//         child: CustomScrollView(
//           slivers: [
//
//             // ================= TOP BAR =================
//             SliverToBoxAdapter(
//               child: Padding(
//                 padding: const EdgeInsets.symmetric(
//                   horizontal: 16,
//                   vertical: 10,
//                 ),
//                 child: Row(
//                   children: [
//                     const Icon(
//                       Icons.arrow_back_ios_new,
//                       size: 20,
//                     ),
//
//                     const Spacer(),
//
//                     const Text(
//                       'Andrew',
//                       style: TextStyle(
//                         fontSize: 17,
//                         fontWeight: FontWeight.bold,
//                       ),
//                     ),
//
//                     const Spacer(),
//
//                     const Icon(
//                       Icons.more_horiz,
//                       size: 25,
//                     ),
//                   ],
//                 ),
//               ),
//             ),
//
//             // ================= PROFILE SECTION =================
//             SliverToBoxAdapter(
//               child: Padding(
//                 padding: const EdgeInsets.symmetric(
//                   horizontal: 16,
//                 ),
//                 child: Column(
//                   children: [
//
//                     // PROFILE PHOTO + STATS
//                     Row(
//                       crossAxisAlignment: CrossAxisAlignment.center,
//                       children: [
//
//                         // PROFILE PHOTO
//                         ClipOval(
//                           child: Image.asset(
//                             'assets/images/shinchan.webp',
//                             width: 70,
//                             height: 70,
//                             fit: BoxFit.cover,
//                           ),
//                         ),
//
//                         const SizedBox(width: 25),
//
//                         // STATS
//                         Expanded(
//                           child: Row(
//                             mainAxisAlignment:
//                             MainAxisAlignment.spaceAround,
//                             children: [
//                               _stat('174', 'Posts'),
//                               _stat('772K', 'Followers'),
//                               _stat('714', 'Following'),
//                             ],
//                           ),
//                         ),
//                       ],
//                     ),
//
//                     const SizedBox(height: 10),
//
//                     // NAME
//                     const Align(
//                       alignment: Alignment.centerLeft,
//                       child: Text(
//                         'Shinchan',
//                         style: TextStyle(
//                           fontSize: 14,
//                           fontWeight: FontWeight.bold,
//                         ),
//                       ),
//                     ),
//
//                     const SizedBox(height: 2),
//
//                     // BIO
//                     const Align(
//                       alignment: Alignment.centerLeft,
//                       child: Text(
//                         'Artist\n'
//                             'DESIGNER\n'
//                             'isabella@art.design\n'
//                             'Followed by jenna and anna',
//                         style: TextStyle(
//                           fontSize: 12,
//                           height: 1.3,
//                         ),
//                       ),
//                     ),
//
//                     const SizedBox(height: 10),
//
//                     // ================= BUTTONS =================
//                     Row(
//                       children: [
//
//                         Expanded(
//                           child: _button(
//                             'Follow',
//                             blue: true,
//                           ),
//                         ),
//
//                         const SizedBox(width: 5),
//
//                         Expanded(
//                           child: _button('Message'),
//                         ),
//
//                         const SizedBox(width: 5),
//
//                         Expanded(
//                           child: _button('Email'),
//                         ),
//
//                         const SizedBox(width: 5),
//
//                         Container(
//                           height: 34,
//                           width: 40,
//                           decoration: BoxDecoration(
//                             border: Border.all(
//                               color: Colors.grey.shade300,
//                             ),
//                             borderRadius:
//                             BorderRadius.circular(4),
//                           ),
//                           child: const Icon(
//                             Icons.keyboard_arrow_down,
//                             size: 20,
//                           ),
//                         ),
//                       ],
//                     ),
//
//                     const SizedBox(height: 10),
//                   ],
//                 ),
//               ),
//             ),
//
//             // ================= TAB BAR =================
//             SliverToBoxAdapter(
//               child: SizedBox(
//                 height: 48,
//                 child: Row(
//                   children: [
//
//                     _tab(
//                       Icons.grid_on,
//                       0,
//                     ),
//
//                     _tab(
//                       Icons.video_collection_outlined,
//                       1,
//                     ),
//
//                     _tab(
//                       Icons.play_arrow_outlined,
//                       2,
//                     ),
//
//                     _tab(
//                       Icons.person_outline,
//                       3,
//                     ),
//                   ],
//                 ),
//               ),
//             ),
//
//             // ================= IMAGE GRID =================
//             SliverGrid(
//               delegate: SliverChildBuilderDelegate(
//                     (context, index) {
//                   return Image.asset(
//                     images[index],
//                     fit: BoxFit.cover,
//                   );
//                 },
//                 childCount: images.length,
//               ),
//
//               gridDelegate:
//               const SliverGridDelegateWithFixedCrossAxisCount(
//                 crossAxisCount: 3,
//                 crossAxisSpacing: 1,
//                 mainAxisSpacing: 1,
//                 childAspectRatio: 1,
//               ),
//             ),
//           ],
//         ),
//       ),
//
//       // ================= BOTTOM NAVIGATION =================
//       bottomNavigationBar: SafeArea(
//         child: Container(
//           height: 55,
//           decoration: const BoxDecoration(
//             color: Colors.white,
//             border: Border(
//               top: BorderSide(
//                 color: Color(0xFFE0E0E0),
//                 width: 0.7,
//               ),
//             ),
//           ),
//           child: Row(
//             mainAxisAlignment:
//             MainAxisAlignment.spaceAround,
//             children: [
//
//               _bottomIcon(
//                 Icons.home_filled,
//                 0,
//               ),
//
//               _bottomIcon(
//                 Icons.search,
//                 1,
//               ),
//
//               _bottomIcon(
//                 Icons.video_collection_outlined,
//                 2,
//               ),
//
//               _bottomIcon(
//                 Icons.shopping_bag_outlined,
//                 3,
//               ),
//
//               _bottomIcon(
//                 Icons.person_outline,
//                 4,
//               ),
//             ],
//           ),
//         ),
//       ),
//     );
//   }
//
//   // =========================================================
//   // STAT WIDGET
//   // =========================================================
//
//   Widget _stat(
//       String number,
//       String title,
//       ) {
//     return Column(
//       children: [
//         Text(
//           number,
//           style: const TextStyle(
//             fontSize: 16,
//             fontWeight: FontWeight.bold,
//           ),
//         ),
//
//         const SizedBox(height: 2),
//
//         Text(
//           title,
//           style: const TextStyle(
//             fontSize: 12,
//           ),
//         ),
//       ],
//     );
//   }
//
//   // =========================================================
//   // BUTTON
//   // =========================================================
//
//   Widget _button(
//       String text, {
//         bool blue = false,
//       }) {
//     return Container(
//       height: 34,
//       alignment: Alignment.center,
//       decoration: BoxDecoration(
//         color: blue
//             ? const Color(0xFF3797EF)
//             : Colors.white,
//         border: Border.all(
//           color: blue
//               ? const Color(0xFF3797EF)
//               : Colors.grey.shade300,
//         ),
//         borderRadius: BorderRadius.circular(4),
//       ),
//       child: Text(
//         text,
//         style: TextStyle(
//           fontSize: 12,
//           fontWeight: FontWeight.w500,
//           color: blue
//               ? Colors.white
//               : Colors.black,
//         ),
//       ),
//     );
//   }
//
//   // =========================================================
//   // PROFILE TAB
//   // =========================================================
//
//   Widget _tab(
//       IconData icon,
//       int index,
//       ) {
//     final bool selected = selectedTab == index;
//
//     return Expanded(
//       child: GestureDetector(
//         onTap: () {
//           setState(() {
//             selectedTab = index;
//           });
//         },
//         child: Container(
//           decoration: BoxDecoration(
//             border: Border(
//               bottom: BorderSide(
//                 color: selected
//                     ? Colors.black
//                     : Colors.transparent,
//                 width: 2,
//               ),
//             ),
//           ),
//           child: Icon(
//             icon,
//             size: 22,
//           ),
//         ),
//       ),
//     );
//   }
//
//   // =========================================================
//   // BOTTOM NAVIGATION ICON
//   // =========================================================
//
//   Widget _bottomIcon(
//       IconData icon,
//       int index,
//       ) {
//     return GestureDetector(
//       onTap: () {
//         setState(() {
//           selectedBottomNav = index;
//         });
//       },
//       child: Icon(
//         icon,
//         size: 25,
//         color: selectedBottomNav == index
//             ? Colors.black
//             : Colors.grey.shade700,
//       ),
//     );
//   }
// }