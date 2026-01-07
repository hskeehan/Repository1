import pygame
import os
pygame.init()  # Initializes all the required modules of Pygame, setting up everything for using game functionalities.

SCREEN_WIDTH = 800  # Sets the width of the game screen to 800 pixels.
SCREEN_HEIGHT = int(SCREEN_WIDTH * 0.8)  # Sets the height of the game screen to 80% of the width, maintaining a 4:3 aspect ratio.

clock = pygame.time.Clock()  # Creates a Clock object, which is used to manage the game's frame rate.
FPS = 60  # Sets the frame rate to 60 frames per second (FPS), which controls how many frames the game renders per second.

moving_left = False  # Initializes a flag to track if the player is moving left. False means not moving left initially.
moving_right = False  # Initializes a flag to track if the player is moving right. False means not moving right initially.

ml = False  # Initializes a flag for the movement of player 2 (or an enemy). False means player 2 is not moving left initially.
mr = False  # Initializes a flag for the movement of player 2 (or an enemy). False means player 2 is not moving right initially.

gravity = .75  # Sets the gravity value to 0.75, simulating the downward force on characters. The higher the value, the faster they fall.

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # Initializes the game window with the specified width and height (800x640 pixels).
pygame.display.set_caption('Haefan\'s Shooter Game')  # Sets the title of the game window to 'Madison Fischer's Shooter Game'.

background_color = (100, 115, 245)  # Defines the background color of the screen in RGB format, a light blue color.


def draw_background():
    """
    Function to fill the screen with the background color and draw a red line as the ground.
    This is called every frame to redraw the background.
    """
    # Fill the entire screen with the background color (BG).
    # The `screen.fill()` function fills the surface (screen) with the specified color.
    # BG is a variable that stores the RGB value of the background color, which is assumed to be a tuple like (100, 115, 245).
    # The color will fill the entire screen and provide the desired background effect.
    screen.fill(background_color)

    # Draw a red line on the screen at the position where y = 300.
    # `pygame.draw.line()` is used to draw a straight line on the screen.
    # The parameters are:
    #   - The surface to draw on (screen),
    #   - The color of the line (in this case, red, represented as (255, 0, 0)),
    #   - The start position of the line (x=0, y=300),
    #   - The end position of the line (x=SCREEN_WIDTH, y=300).
    # This draws a red horizontal line across the entire width of the screen, which can serve as the "ground" of the game.
    pygame.draw.line(screen, (255, 0, 0), (0, 300), (SCREEN_WIDTH, 300))

#----------------------------------------------------------------------------------------------------------

# self is not a parameter, constructor is a method
# Constructor method to initialize the soldier object
# Class: Soldier
# This class represents a soldier character in the game. The soldier can be either a player or an enemy,
# and it has attributes for health, ammo, grenades, speed, and animations. The class also handles movement,
# jumping, shooting, and grenade throwing for the soldier character.

class Soldier(pygame.sprite.Sprite):
    def __init__(self, x, y, scale, speed, char_type, ammo):
        """
        Constructor method to initialize the Soldier object with specific attributes and animation frames.

        :param x: The initial x-coordinate of the soldier on the screen.
        :param y: The initial y-coordinate of the soldier on the screen.
        :param scale: The scale factor to resize the soldier’s sprites.
        :param speed: The movement speed of the soldier.
        :param char_type: The type of character ('player' or 'enemy'), used to load the respective sprites.
        :param ammo: The initial amount of ammo the soldier has.
        """

        # Initialize the parent class (Sprite class) to use sprite functionalities
        pygame.sprite.Sprite.__init__(self)

        # Setting up the character type for the soldier
        self.char_type = char_type  # The type of character (player or enemy). This helps load the correct sprites.

        # List to store the frames for each animation type (Idle, Run, Jump, Death)
        self.animation_list = []  # This will hold the images for each animation.

        # Initialize other necessary attributes for the soldier
        self.frame_index = 0  # The current frame index for the animation.
        self.update_time = pygame.time.get_ticks()  # Timestamp to control the timing of the animations.
        self.action = 0  # The current action (animation), initially set to "Idle" (0).
        self.jump = False  # Boolean flag to check if the soldier is attempting to jump.
        self.in_air = False  # Boolean flag to check if the soldier is in the air.
        self.ammo = ammo  # Sets the initial ammo count for the soldier.
        self.ammo_cooldown = 0  # Cooldown timer for the ammo to prevent rapid firing.

        # List of possible animation types for the soldier (Idle, Run, Jump, Death)
        animation_types = ['Idle', 'Run', 'Jump', 'Death']

        # Loop through the animation types to load the corresponding frames
        for animation in animation_types:
            temp_list = []  # Temporary list to hold frames for this specific animation
            num_frames = len(os.listdir(
                f'img/{self.char_type}/{animation}'))  # Number of frames in the current animation folder (e.g., 5 frames in 'Idle' folder)

            # Loop through the frames of the current animation and load them
            for i in range(num_frames):
                # Load the image for each frame, scale it based on the provided scale factor
                img = pygame.image.load(
                    f'img/{self.char_type}/{animation}/{i}.png')  # Load the image for the current frame
                img = pygame.transform.scale(img, (
                int(img.get_width() * scale), int(img.get_height() * scale)))  # Scale the image to the required size
                temp_list.append(img)  # Add the scaled image to the temporary list

            # Add the list of frames for the current animation to the animation list
            self.animation_list.append(temp_list)  # Add all frames for this animation to the animation list

        # Set the initial image of the soldier (the first frame of the first animation)
        self.image = self.animation_list[self.action][
            self.frame_index]  # Set the image to the first frame of the 'Idle' animation

        # Create a rectangle (hitbox) around the image for collision detection
        self.rect = self.image.get_rect()  # Get the rectangular boundaries of the current image
        self.rect.center = (x, y)  # Set the rectangle's center to the initial (x, y) position passed to the constructor

        # Initialize other movement-related attributes
        self.direction = 1  # The direction of movement (1 means right, -1 means left). Starts with right.
        self.flip = False  # This flag will be used to flip the sprite when moving left.
        self.speed = speed  # The speed at which the soldier moves.
        self.velocity_y = 0  # The vertical velocity, used for gravity and jumping. Starts at 0.

    #---------------------------------------------------------------------------------------------------------------------------------
# 3 variables that make object an object
    def draw(self): # for every soldier object

        """
        Draws the soldier's image to the screen. It flips the image if the soldier is facing left.

        :param self: The current instance of the Soldier class, containing the character's image, flip status, and position.
        """

        # The `flip` attribute controls whether the character image should be flipped horizontally.
        # If `self.flip` is True, it indicates that the character is facing left, and the image should be flipped.
        # If `self.flip` is False, the character is facing right, and the image remains in its original orientation.

        # `pygame.transform.flip(self.image, self.flip, False)` is used to flip the image:
        # - `self.image`: The current image of the soldier that needs to be drawn.
        # - `self.flip`: A boolean value indicating whether to flip the image horizontally (True means flip, False means no flip).
        # - `False`: This is the second argument which controls vertical flipping. We leave it as False since we do not want the image to flip vertically.

        # After flipping (if needed), we use `screen.blit` to draw the flipped image at the position of the soldier.
        # `self.rect` contains the position and size of the soldier. The `blit()` method draws the image at the location defined by `self.rect`.

        screen.blit(pygame.transform.flip(self.image,self.flip, False), self.rect) # flips soldiers way they are going
        #screens the object -- blit is a method that shows self.image and self.rect-- flip is also a method



    # Method: move
    # This method handles the movement of the soldier, including moving left, right, and jumping.
    # It updates the horizontal (x) and vertical (y) position of the soldier based on the player's input.

    def move(self, moving_left, moving_right):
        """
        Handles the movement of the soldier, including horizontal movement and jumping.

        :param moving_left: A boolean flag indicating if the soldier should move left.
        :param moving_right: A boolean flag indicating if the soldier should move right.
        """

        # Local variables to track movement in the x (horizontal) and y (vertical) directions.
        # dx will handle horizontal movement (left/right), dy will handle vertical movement (jumping/gravity).
        dx = 0  # Horizontal movement (left/right). Starts at 0 (no movement).
        dy = 0  # Vertical movement (jumping/falling). Starts at 0 (no movement).

        # Check if the soldier is moving left. If so, update dx and flip the sprite.
        if moving_left:
            dx = -self.speed  # Move the soldier to the left. The negative value moves it left on the screen.
            self.flip = True  # Set the flip flag to True so the sprite will be flipped horizontally (left-facing).
            self.direction = -1  # Set the movement direction to left (-1).

        # Check if the soldier is moving right. If so, update dx and reset the flip flag.
        if moving_right:
            dx = self.speed  # Move the soldier to the right. The positive value moves it right on the screen.
            self.flip = False  # Set the flip flag to False to display the sprite facing right.
            self.direction = 1  # Set the movement direction to right (+1).

        # Check if the soldier is attempting to jump and is not already in the air.
        if self.jump == True and self.in_air == False:
            self.jump = False  # Set the jump flag to False after the jump starts to prevent continuous jumps.
            self.in_air = True  # Set the in_air flag to True to indicate the soldier is in the air (jumping).
            self.velocity_y = -15  # Set the vertical velocity to -15 to move the soldier upward (jump height).

        # Apply gravity to the vertical velocity.
        # Gravity pulls the soldier down, so we add a constant value to velocity_y each frame.
        self.velocity_y += gravity  # Increase the velocity_y by the gravity value to simulate falling.

        # Limit the falling speed. If velocity_y exceeds a certain value, stop it from getting too fast.
        if self.velocity_y > 10:  # Maximum fall speed is capped at 10.
            self.velocity_y = 10  # Prevent the soldier from falling too fast (terminal velocity).

        # Update the vertical position of the soldier (dy) based on the current vertical velocity.
        dy += self.velocity_y  # Apply gravity's effect to the vertical position.

        # Check if the soldier has hit the ground. If the soldier's bottom position exceeds the ground level (300), stop falling.
        if self.rect.bottom + dy > 300:  # The ground level is at y = 300, so we check if the soldier is below this.
            dy = 300 - self.rect.bottom  # If

    def update_animation(self):
        """
        Updates the current animation frame based on the elapsed time. This method is used to cycle through the frames
        of the current animation and to slow down the animation change for smoother transitions.

        The method checks the elapsed time since the last frame update and adjusts the frame index to display the next frame.
        """

        # Define the cooldown time (in milliseconds) between each frame update to slow down the animation.
        cooldown = 100  # This value controls how quickly the animation changes; higher values will slow down the animation.

        # Update the current image to the frame at the current action and frame index.
        # The 'action' represents the current animation (e.g., 'Idle', 'Run', 'Jump', etc.), and 'frame_index' points to the specific frame in the animation.
        self.image = self.animation_list[self.action][self.frame_index]  # Get the current frame of the animation.

        # Check if enough time has passed (based on cooldown) since the last frame update.
        if pygame.time.get_ticks() - self.update_time > cooldown:
            # Update the time when the frame was last changed to the current time.
            self.update_time = pygame.time.get_ticks()  # Get the current time in milliseconds.

            # Move to the next frame in the animation.
            self.frame_index += 1  # Increment the frame index to show the next frame in the animation.

        # If the frame index exceeds the total number of frames in the current animation, reset it to 0 to loop the animation.
        if self.frame_index >= len(self.animation_list[self.action]):
            # Reset the frame index to 0 to restart the animation from the beginning.
            self.frame_index = 0  # Loop the animation by resetting the frame index.




    def update(self):
        """
        The update method is called to update the soldier's state in the game, including animations, cooldowns, and other attributes.
        This method is intended to be called regularly (e.g., once per frame) to update the soldier's behavior.

        It handles the following:
        - Updates the animation by calling `update_animation()`.
        - Decreases the ammo cooldown to allow reloading or shooting after a certain delay.
        """

        # Update the animation to the next frame based on the elapsed time.
        self.update_animation()  # This method cycles through the animation frames and updates the soldier's image.

        # If there is an active ammo cooldown, reduce the cooldown counter to allow actions after some delay.
        if self.ammo_cooldown > 0:
            # Decrease the ammo cooldown by 1, effectively reducing the time until the soldier can shoot again.
            self.ammo_cooldown -= 1  # Countdown the ammo cooldown until it reaches 0.



    def update_action(self, new_action):
        """
        Updates the current action of the soldier (e.g., idle, running, jumping, or death).
        This method ensures that the soldier's animation is switched when the action changes.

        It performs the following tasks:
        - Checks if the current action is different from the new action.
        - If the action has changed, it updates the animation state, resets the frame index,
          and sets the appropriate timestamp for the animation.

        :param new_action: The new action that the soldier should perform (e.g., 'Idle', 'Run', 'Jump', 'Death').
        """

        # Check if the new action is different from the current action
        if new_action != self.action:
            # If the action has changed, set the soldier's current action to the new action
            self.action = new_action  # Update the soldier's action to the new action

            # Reset the frame index to 0, so the animation starts from the first frame of the new action
            self.frame_index = 0  # Start from the first frame of the new animation

            # Update the time to the current time (pygame's time) to ensure the animation timing starts fresh
            self.update_time = pygame.time.get_ticks()  # Reset the animation timer to the current time

    def shoot(self):
        """
        Handles the shooting action for the soldier.
        This method checks if the soldier has ammo available and if the ammo cooldown has expired.
        If both conditions are met, it creates a bullet, adds it to the bullet group, and reduces the ammo.

        The cooldown ensures the soldier cannot shoot continuously without a delay.

        :return: None
        """

        # Check if the soldier has ammo and if the ammo cooldown period has passed
        if self.ammo > 0 and self.ammo_cooldown == 0:
            # If both conditions are met, start the cooldown period (this prevents continuous shooting)
            self.ammo_cooldown = 20  # Set the cooldown to 20 frames (this is a delay between shots)

            # Create a new bullet at the center of the soldier's current position
            # The bullet's direction is based on the soldier's facing direction
            bullet = Bullet(self.rect.centerx, self.rect.centery, self.direction)

            # Add the newly created bullet to the bullet group
            # bullet_group is a group that contains all active bullets in the game
            bullet_group.add(bullet)

            # Decrease the soldier's ammo by 1 since a shot has been fired
            self.ammo -= 1  # Reduce the ammo count by 1 for each shot


bullet_img = pygame.image.load('img/icons/bullet.png')  # Load the bullet image from the specified file path


# -------------------------------------------------------------------------------------------------------------
class Bullet(pygame.sprite.Sprite):
    """
    This class represents a bullet in the game. It is a subclass of `pygame.sprite.Sprite`,
    which makes it an entity that can be managed by pygame’s sprite system.

    The `Bullet` class handles the properties of a bullet, such as its image, position, speed,
    and direction. It also allows the bullet to be updated and moved across the screen.

    :param x: The x-coordinate for the starting position of the bullet.
    :param y: The y-coordinate for the starting position of the bullet.
    :param direction: The direction in which the bullet will move (1 for right, -1 for left).
    """

    def __init__(self, x, y, direction):  # Constructor method to initialize the bullet object
        pygame.sprite.Sprite.__init__(
            self)  # Initialize the parent Sprite class, allowing this object to be treated as a sprite

        self.speed = 10  # The bullet's speed (how many pixels it moves per frame). This controls how fast the bullet travels across the screen.

        self.image = bullet_img  # Set the bullet's image to the preloaded bullet image. This image will be used to display the bullet on screen.

        self.rect = self.image.get_rect()  # Create a rectangle (rect) around the image for collision detection and positioning purposes.

        self.rect.center = (x,
                            y)  # Set the center of the bullet's rect to the given x, y coordinates, which positions the bullet on the screen.

        self.direction = direction  # Store the direction the bullet will travel in. This could be 1 (right) or -1 (left), depending on the soldier’s facing direction.

        def update(self):
            """
            This method is responsible for updating the position of the bullet based on its direction and speed.
            The update method is called every frame to move the bullet across the screen.

            The bullet's position is adjusted horizontally based on its direction (left or right)
            and its speed.

            - The bullet's x-coordinate is updated by adding or subtracting the speed, depending on the direction.
            - This allows the bullet to move in the game world.
            """
            self.rect.x += self.direction * self.speed  # Update the horizontal position of the bullet

    # -------------------------------------------------------------------------------------------------------------
    bullet_group = pygame.sprite.Group()
    """
    The `bullet_group` is a pygame sprite group that will contain all the bullets in the game.
    - A sprite group is used to manage multiple sprite objects as a collective entity. 
    - All bullets will be added to this group so that they can be updated and drawn together.
    - The sprite group will handle the collision detection, updating, and drawing of all the bullets at once.

    `bullet_group` will store instances of the Bullet class and manage their life cycle within the game.

    `pygame.sprite.Group()` creates an empty group that will be populated with bullet instances.
    """


# Creating the first soldier object, which represents the player character
player = Soldier(200, 200, 3, 5, "player", 20)
# Constructor call for the Soldier class:
#  - 200, 200: These are the x, y coordinates for the player's initial position on the screen.
#  - 3: The scale factor for resizing the player's sprites. It means the sprites will be scaled by 3 times their original size.
#  - 5: The speed at which the player will move. The higher the value, the faster the player moves.
#  - "player": The type of the character. This determines which set of animations and behaviors the soldier will have (in this case, for the player).
#  - 20: The initial amount of ammo the player has. This value can be adjusted to fit the game mechanics.

# Creating the second soldier object, which represents an enemy character
player2 = Soldier(400, 200, 3, 5, "enemy", 20)
# Constructor call for the Soldier class:
#  - 400, 200: These are the x, y coordinates for the enemy's initial position on the screen.
#  - 3: The scale factor for resizing the enemy's sprites, scaled by 3 times their original size.
#  - 5: The speed at which the enemy will move.
#  - "enemy": The type of the character. This differentiates the behavior and animations of the enemy soldier from the player soldier.
#  - 20: The initial amount of ammo the enemy has.

# Initializing flags for the shooting state of both the player and the enemy
player_shoot = False  # Flag to track if the player is currently shooting. Initially set to False.
player2_shoot = False  # Flag to track if the enemy is currently shooting. Initially set to False.
# Main game loop starts
run = True  # A flag to control the game loop
while run:  # Loop will continue until 'run' is set to False
    clock.tick(FPS)  # Controls the frame rate (FPS) to ensure the game runs at a consistent speed.
    draw_background()  # Draws the background on the screen (clears the screen before drawing new elements)

    # Check if the player or the enemy should shoot
    if player_shoot:  # If the player has triggered a shot (by pressing the shoot button)
        player.shoot()  # Call the shoot method for the player to shoot a bullet
    if player2_shoot:  # If the enemy has triggered a shot
        player2.shoot()  # Call the shoot method for the enemy to shoot a bullet

    # Update the player's action (animation state)
    if player.in_air:  # If the player is in the air (jumping)
        player.update_action(2)  # Set action to 'Jump' (animation index 2)
    elif moving_left or moving_right:  # If the player is moving left or right
        player.update_action(1)  # Set action to 'Run' (animation index 1)
    else:  # If the player is standing still
        player.update_action(0)  # Set action to 'Idle' (animation index 0)

    # Update the enemy's action (animation state)
    if player2.in_air:  # If the enemy is in the air (jumping)
        player2.update_action(2)  # Set action to 'Jump' (animation index 2)
    elif ml or mr:  # If the enemy is moving left or right
        player2.update_action(1)  # Set action to 'Run' (animation index 1)
    else:  # If the enemy is standing still
        player2.update_action(0)  # Set action to 'Idle' (animation index 0)

    # Update the status of both the player and the enemy (this includes animation and bullet cooldown)
    player.update()  # Update the player’s state (animation and cooldowns)
    player2.update()  # Update the enemy’s state

    # Draw the player and enemy to the screen
    player.draw()  # Draw the player using the draw method from the Soldier class
    player2.draw()  # Draw the enemy using the draw method from the Soldier class

    # Move the player and the enemy based on their respective movement flags
    player.move(moving_left, moving_right)  # Call the move method to move the player based on the flags
    player2.move(ml, mr)  # Call the move method to move the enemy based on the flags

    # Update and draw all bullets in the bullet_group
    bullet_group.update()  # Update the bullets (move them, check for collisions, etc.)
    bullet_group.draw(screen)  # Draw all the bullets on the screen

    # Handle all events (keyboard input, window close requests, etc.)
    for event in pygame.event.get():  # Loop through all events in the event queue
        if event.type == pygame.QUIT:  # If the user closes the game window
            run = False  # Stop the game loop

        if event.type == pygame.KEYDOWN:  # If a key is pressed down
            # PLAYER 1's ACTIONS (using W, A, S, D keys):
            if event.key == pygame.K_w:  # If the 'W' key is pressed (jump)
                player.jump = True  # Set the player's jump state to True
            if event.key == pygame.K_a:  # If the 'A' key is pressed (move left)
                moving_left = True  # Set moving_left flag to True
            if event.key == pygame.K_d:  # If the 'D' key is pressed (move right)
                moving_right = True  # Set moving_right flag to True
            if event.key == pygame.K_s:  # If the 'S' key is pressed (shoot)
                player_shoot = True  # Set the player_shoot flag to True

            # PLAYER 2's ACTIONS (using arrow keys):
            if event.key == pygame.K_UP:  # If the 'Up' arrow key is pressed (jump)
                player2.jump = True  # Set the enemy's jump state to True
            if event.key == pygame.K_LEFT:  # If the 'Left' arrow key is pressed (move left)
                ml = True  # Set ml (enemy move left flag) to True
            if event.key == pygame.K_RIGHT:  # If the 'Right' arrow key is pressed (move right)
                mr = True  # Set mr (enemy move right flag) to True
            if event.key == pygame.K_DOWN:  # If the 'Down' arrow key is pressed (shoot)
                player2_shoot = True  # Set the player2_shoot flag to True

        if event.type == pygame.KEYUP:  # If a key is released
            # PLAYER 1's KEYUP EVENTS (stop movement or actions)
            if event.key == pygame.K_a:  # If the 'A' key is released (stop moving left)
                moving_left = False  # Set moving_left flag to False
            if event.key == pygame.K_d:  # If the 'D' key is released (stop moving right)
                moving_right = False  # Set moving_right flag to False

            # PLAYER 2's KEYUP EVENTS (stop movement or actions)
            if event.key == pygame.K_LEFT:  # If the 'Left' arrow key is released (stop moving left)
                ml = False  # Set ml (enemy move left flag) to False
            if event.key == pygame.K_RIGHT:  # If the 'Right' arrow key is released (stop moving right)
                mr = False  # Set mr (enemy move right flag) to False

    pygame.display.update()  # Update the display to reflect changes to the screen


pygame.quit()