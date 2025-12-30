# Use Node.js for building and running the Vue app
FROM node:14

# Set the working directory in the container
WORKDIR /app

# Install Vue CLI globally
# This allows us to use the 'vue' command inside the container
RUN npm install -g @vue/cli

# Copy package files and install dependencies
# We do this before copying the code to leverage Docker cache
COPY package*.json ./
RUN npm install

# Copy the rest of the frontend code
COPY . .

# Vue.js default port for the dev server
EXPOSE 8080

# Start the development server with hot-reload
CMD ["npm", "run", "serve"]