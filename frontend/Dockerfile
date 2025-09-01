# Use the official NGINX base image
FROM nginx:alpine

# Copy the HTML file to the NGINX web directory
COPY index.html /usr/share/nginx/html/

# Expose port 80
EXPOSE 80

# Start NGINX (this is the default command for the nginx image)
CMD ["nginx", "-g", "daemon off;"]