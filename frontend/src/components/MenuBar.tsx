import * as React from "react";
import { useNavigate } from "react-router-dom";
import AppBar from "@mui/material/AppBar";
import Box from "@mui/material/Box";
import Toolbar from "@mui/material/Toolbar";
import Button from "@mui/material/Button";
import ApiIcon from '@mui/icons-material/Api';

function MenuBar() {
  const navigate = useNavigate();

  const handleSwaggerClick = () => {
    window.open("/swagger/", "_blank");
  };

  return (
    <AppBar position="fixed">
      <Toolbar
        variant="dense"
        sx={{
          backgroundColor: "rgba(0,0,0,0.5)",
        }}
        disableGutters
      >
        <Box
          sx={{
            flexGrow: 1,
            width: "auto",
            height: "auto",
            display: { xs: "none", md: "flex" },
            ml: 1,
          }}
        >
          <img src="/volico_text.svg" width="auto" height="auto" />
        </Box>
        
         <Box sx={{ mr: 2 }}>
          <Button
            variant="contained"
            color="primary"
            startIcon={<ApiIcon />}
            onClick={handleSwaggerClick}
            sx={{
              backgroundColor: "#ff6e42",
              '&:hover': {
                backgroundColor: "#ff5722",
              },
            }}
          >
            Swagger
          </Button>
        </Box>
      </Toolbar>
    </AppBar>
  );
}

export default MenuBar;