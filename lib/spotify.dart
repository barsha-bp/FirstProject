import 'package:flutter/material.dart';

class SpotifyScreen extends StatelessWidget {
  const SpotifyScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF121212),

      body: SafeArea(
        child: SingleChildScrollView(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(10, 14, 10, 30),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [

                // =========================================================
                // TOP BAR
                // =========================================================

                Row(
                  children: [
                    const Expanded(
                      child: Text(
                        'Recently played',
                        style: TextStyle(
                          color: Colors.white,
                          fontSize: 16,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),

                    _topIcon(Icons.notifications_none),

                    _topIcon(Icons.history),

                    _topIcon(Icons.settings_outlined),
                  ],
                ),

                const SizedBox(height: 10),

                // =========================================================
                // RECENTLY PLAYED ARTISTS
                // =========================================================

                Row(
                  children: [
                    _artistItem(
                      image: 'assets/images/lana-del-rey.webp',
                      name: 'Lana Del Rey',
                    ),

                    const SizedBox(width: 16),

                    _artistItem(
                      image: 'assets/images/Saint_Avangelina.jpg',
                      name: 'Saint Avangelina',
                    ),
                  ],
                ),

                const SizedBox(height: 28),

                // =========================================================
                // SPOTIFY WRAPPED
                // =========================================================

                Row(
                  children: [
                    Container(
                      width: 34,
                      height: 34,
                      decoration: BoxDecoration(
                        color: const Color(0xFFB7D934),
                        borderRadius: BorderRadius.circular(2),
                      ),
                      child: const Center(
                        child: Text(
                          '2021',
                          style: TextStyle(
                            color: Color(0xFF33205D),
                            fontSize: 8,
                            fontWeight: FontWeight.w900,
                          ),
                        ),
                      ),
                    ),

                    const SizedBox(width: 7),

                    const Text(
                      '#SPOTIFYWRAPPED',
                      style: TextStyle(
                        color: Color(0xFF777777),
                        fontSize: 8,
                        fontWeight: FontWeight.w500,
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: 3),

                const Text(
                  'Your 2021 in review',
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                  ),
                ),

                const SizedBox(height: 10),

                // =========================================================
                // TOP SONGS + TOP ARTISTS
                // =========================================================

                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Expanded(
                      child: _squareCard(
                        image: 'assets/images/top songs.jpg',
                        title: 'Your Top Songs 2021',
                      ),
                    ),

                    const SizedBox(width: 10),

                    Expanded(
                      child: _squareCard(
                        image: 'assets/images/top_artist.jpg',
                        title: 'Your Artists Revealed',
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: 28),

                // =========================================================
                // EDITOR'S PICKS
                // =========================================================

                const Text(
                  "Editor's picks",
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 18,
                    fontWeight: FontWeight.bold,
                  ),
                ),

                const SizedBox(height: 10),

                // =========================================================
                // EDITOR'S PICK CARDS
                // =========================================================

                Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Expanded(
                      child: _editorCard(
                        image: 'assets/images/billie_Eillish.jpg',
                        title:
                        'Ed Sheeran, Big Sean, Juice WRLD, Post Malone',
                      ),
                    ),

                    const SizedBox(width: 10),

                    Expanded(
                      child: _editorCard(
                        image: 'assets/images/jennie_ruby_jane.jpg',
                        title:
                        'Mitski, Tame Impala, Glass Animals, Charli XCX',
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: 20),
              ],
            ),
          ),
        ),
      ),
    );
  }

  // =========================================================
  // TOP BAR ICON
  // =========================================================

  Widget _topIcon(IconData icon) {
    return IconButton(
      onPressed: () {},
      padding: EdgeInsets.zero,
      constraints: const BoxConstraints(
        minWidth: 34,
        minHeight: 34,
      ),
      icon: Icon(
        icon,
        color: Colors.white,
        size: 19,
      ),
    );
  }

  // =========================================================
  // ARTIST ITEM
  // =========================================================

  Widget _artistItem({
    required String image,
    required String name,
  }) {
    return SizedBox(
      width: 70,
      child: Column(
        children: [
          ClipOval(
            child: Image.asset(
              image,
              width: 62,
              height: 62,
              fit: BoxFit.cover,
            ),
          ),

          const SizedBox(height: 6),

          Text(
            name,
            maxLines: 1,
            overflow: TextOverflow.ellipsis,
            textAlign: TextAlign.center,
            style: const TextStyle(
              color: Colors.white,
              fontSize: 10,
            ),
          ),
        ],
      ),
    );
  }

  // =========================================================
  // SQUARE CARD
  // =========================================================

  Widget _squareCard({
    required String image,
    required String title,
  }) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        AspectRatio(
          aspectRatio: 1,
          child: ClipRRect(
            borderRadius: BorderRadius.circular(2),
            child: Image.asset(
              image,
              fit: BoxFit.cover,
            ),
          ),
        ),

        const SizedBox(height: 5),

        Text(
          title,
          maxLines: 1,
          overflow: TextOverflow.ellipsis,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 10,
          ),
        ),
      ],
    );
  }

  // =========================================================
  // EDITOR'S PICK CARD
  // =========================================================

  Widget _editorCard({
    required String image,
    required String title,
  }) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        AspectRatio(
          aspectRatio: 0.82,
          child: ClipRRect(
            borderRadius: BorderRadius.circular(2),
            child: Image.asset(
              image,
              fit: BoxFit.cover,
            ),
          ),
        ),

        const SizedBox(height: 5),

        Text(
          title,
          maxLines: 2,
          overflow: TextOverflow.ellipsis,
          style: const TextStyle(
            color: Color(0xFF9E9E9E),
            fontSize: 8,
            height: 1.2,
          ),
        ),
      ],
    );
  }
}